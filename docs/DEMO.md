**繁體中文** · [English](en/DEMO.md)　/　[專案首頁](../README.md)　/　[安裝與啟動](INSTALL.md)　/　[版本紀錄](../CHANGELOG.md)

# M8 開機演示與故障對照

![依 M8 實機記錄重繪的交接畫面](assets/m8.svg)

上圖把已觀察到的讀數放在一起，方便對照。下文將新版預期輸出與舊版實機證據分開列出。

## 一次開機，分三段看

```mermaid
flowchart TD
    A["HTC FASTBOOT USB · 原選單"] --> B["USB 暫載韌體 · 驗證卡片與 BCD"]
    B --> C["efi · Windows 目錄的 BOOTMGFW.EFI"]
    B --> D["lumia · EFI 目錄的 BOOTARM.EFI"]
    C --> E["UEFI LoadImage 與 StartImage"]
    D --> E
    E --> F["讀取 MainOS 磁區"]
    F --> G["ExitBootServices"]
    G -.-> H["待驗證 · Windows 核心與畫面"]
```

### 1　Mac 的終端機

這是 V2.6 `efi` 模式依程式碼整理的預期片段，省略重複輸出。第一輪 `m8-sd` 讀的是標準路徑，可能看到 `BOOTMGFW bytes` 為零。要看傳送 FD 之後，第二輪是否選到 Windows 目錄的檔案。

```text
RM1045 layout OK
Windows Boot EFI selected
BOOTMGFW CRC32: 0x4b1bc8d7
EFI files differ
Starting Windows/Boot/EFI/BOOTMGFW.EFI
FD CRC32: PASS; RAM copy complete
Leaving LK2nd. USB will disconnect.
```

到這裡只能確認載入器已選檔並準備跳轉。接下來請觀察手機。

### 2　手機中段的白字

| 欄位 | 如何判讀 |
|---|---|
| `V2.6 WIN EFI` | 新入口的映像已載入，裝置路徑檢查通過，準備執行。 |
| `V2.6 BOOTARM` | 這次走原本的入口。使用 BLT 時也會顯示同一行。 |
| `SD ERROR` | 0 表示尚未記錄讀卡錯誤。非零時拍下錯誤碼和 `LAST ABS LBA`。 |
| `BCD FILE READS` 與 `BCD SECTORS` | 程式可直接讀取磁區。檔案讀取為零時，也可能已讀取 BCD 所在磁區。 |
| `MAINOS SECTORS` | 第二分割區的累計讀取量，包含重讀。非零表示已存取該區，無法單獨證明核心已執行。 |
| `EBS RETURN OK` | 退出開機服務成功。此後原本的 UEFI 讀卡及螢幕紀錄可能不再更新。 |

### 3　頂部短色塊

頂部兩列短色塊和背景的全寬彩條是不同訊號。數值相同時，這兩列是很重要的比對線索。

| 位置 | 左 | 中 | 右 |
|---|---|---|---|
| 第一列，虛擬位址切換 | 藍色，進入 `SetVirtualAddressMap` | 黃色，通過初始檢查 | 綠色，抵達轉換尾端 |
| 第二列，退出事件與服務 | 白色，收到退出事件 | 黃色，收到時間查詢 | 洋紅色，收到變數服務呼叫 |

第二列的服務標記只在退出事件之後、虛擬位址轉換通知之前嘗試寫入。若當時無法確認畫面記憶體的對應，程式會略過標記。缺少色塊無法判斷 CPU 是否停止。

## 一次實機結果怎麼讀

舊版交接畫面出現 `MAINOS SECTORS 0000A1C0`、`SD ERROR 00000000` 和 `EBS RETURN OK 00000000`。畫面用十六進位，`0xA1C0` 是 41,408 個磁區，以 512 bytes 計約 20.2 MiB。這次已走過早期的讀卡失敗與退出異常，後續進度仍待確認。

## 出錯時先看這裡

| 訊息或現象 | 先做的檢查 |
|---|---|
| `Connect only one M8` 或 `Expected HTC m8_ul` | 僅連接一台手機，確認在原廠 FASTBOOT USB，核對 product 與 modelid。不要略過機型檢查。 |
| `M8 RAM loader timeout` | 查看 USB 是否重新列舉，確認資料線及裝置狀態，回到原廠 FASTBOOT USB 再測。 |
| `hd2 absent` 後接 `SDCC2 card init OK` | 備用讀卡路徑已成功，可繼續觀察。若初始化失敗，關機重插卡片再測。 |
| `FD format or CRC mismatch` | 用全新目錄解壓同一包，重新啟動手機並完整執行腳本。切換工作目錄不會替換已傳到 RAM 的 FD。 |
| `RM1045 SD layout or BCD mismatch` | 核對卡片起始 LBA、分割區大小與 BCD 版本。不要直接改原卡。 |
| `Windows Boot EFI directory missing`、檔案大小或 CRC 不符 | 新入口無法使用該份檔案。確認來源，再用 `lumia` 比對原入口。 |
| `0xc0000225` | Windows Boot Manager 曾回報 BCD 問題。核對完整 BCD、磁碟與分割區識別碼。只有 `regf` 表頭仍不足以確認內容有效。 |
| 紅帶與 `DATA ABORT` | 記下 `FAULT PC`、`DFSR`、`DFAR` 和最後服務。V2.1 曾在退出時出現，V2.2 修正了相關路徑。 |
| 停在 `EBS RETURN OK` | 拍攝整個螢幕，特別是兩列短色塊。下一次只換 EFI 入口，對照最後畫面，不必重寫 SD 卡。 |

回報時請附上版本、啟動指令、最後一段終端輸出及手機全螢幕照片。公開前請遮住序號、IMEI 和個人路徑。
