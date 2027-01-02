**繁體中文** · [English](en/DEMO.md)　/　[專案首頁](../README.md)　/　[安裝與啟動](INSTALL.md)　/　[版本紀錄](../CHANGELOG.md)

# M8 開機演示與故障對照

![依 M8 實機記錄重繪的交接畫面](assets/m8.svg)

上圖把已觀察到的讀數放在一起，方便對照。下文將新版預期輸出與舊版實機證據分開列出。

## 先看獨立測試

`bash m8.sh probe` 會在同一張卡通過前置檢查後，從韌體啟動 M8Probe。它直接使用 DXE 服務，不進入 Windows，也不經過 Windows 路徑的畫面追蹤程式。測試刻意停在結果頁。右側的數值為十六進位。

| 最後的畫面 | 判讀 |
|---|---|
| `PROBE SECTION` 或 `PROBE LOAD` 失敗 | 沒有進入內建應用程式，記下狀態碼。 |
| `PROBE STOP 02 / 03 / 05` | 依序檢查記憶體表、Runtime 指標涵蓋範圍、退出開機服務的結果。記憶體表金鑰失效最多試三次。 |
| `PROBE STOP 06 / 0B` | 檢查位址轉換前後的 `TABLE ERROR MASK`。位元 0 表示 BootServices 未清空，1、2 分別表示系統表、Runtime 表 CRC 異常。 |
| `PROBE STOP 07 / 0C` | 位址轉換前或後的時間查詢失敗，或回傳的日期時間超出測試範圍。 |
| `PROBE STOP 08 / 0A` | 無法建立 ARM32 Runtime 對應，或 `SetVirtualAddressMap` 回傳錯誤。 |
| `PROBE STOP 0E` | 變數查詢未得到預期的 `EFI_NOT_FOUND`。單獨看到 `8000000E` 是這個查詢的正常結果。 |
| `PROBE PASS` | 韌體完成了等址轉換和服務測試。Windows 可能使用不同的映射，核心和裝置驅動仍待實機確認。 |

若最後只看到 `ENTER`，保留該行及上方數值。沒有回傳訊息只能確認最後一次畫面更新的位置。需要手動重啟。

### V3.8 退出開機服務後的訊號

V3.7 實機四個 HEADER 均為 1，MainOS 共讀取 41,457 個磁區，SD ERROR 為零，最後顯示 EBS OK。沿用原卡，回到 FASTBOOT USB，放開音量鍵，執行 `bash m8.sh handoff`。這次額外請求在 UEFI 執行階段保留畫面記憶體對應，方便追蹤位址轉換。若要對照，可在另一次開機使用 `bash m8.sh winload`。兩者都不能單靠讀檔結果判定核心已啟動。

拍下整個螢幕，保留頂端四排色塊。RT FB MAP 顯示 1 表示最終記憶體表含完整的執行階段顯示區，0 表示未觀察到，FFFFFFFF 表示無法核對記憶體表金鑰。其他 EFI 錯誤碼代表登記失敗。登記失敗仍會嘗試啟動。

| handoff 色塊 | 左 | 中 | 右 |
|---|---|---|---|
| 第一排 | 藍色，進入 SetVirtualAddressMap | 黃色，接受切換 | 綠色，即將成功返回 |
| 第二排 | 白色，收到退出事件 | 黃色，切換前查詢時間 | 洋紅，切換前呼叫變數服務 |
| 第三排 | 紅色，切換前要求重設 | 青色，收到位址切換通知 | 綠色，顯示位址轉換成功。紅色表示失敗 |
| 第四排 | 綠色，切換後查詢時間 | 洋紅，切換後呼叫變數服務 | 紅色，切換後要求重設 |

灰色表示尚無可見訊號。對應無效或顯示區已被覆寫都可能看不到色塊。即使位址轉換成功，也不能據此判定 Windows 已完成啟動。

需要 Python 3，並保留 ~/Downloads/M8-Lumia-v2 下的 M8-V2-SD.img 或原始 EFIESP.img.partial。這個模式必須能核對本機 BCD，若失敗，請保留終端機訊息。程式會比對管理員、一次性順序、預設項目、路徑與裝置欄位。它會傳送一次性識別碼的位置，以及可用的檔頭磁區編號。手機核對原始校驗碼、舊識別碼和 48 個磁區後，只在 RAM 將該項目指向原本的預設載入器。保留 BOOTARM 入口，不模擬按鍵，也不建立首次開機標記。

| 畫面 | 判讀 |
|---|---|
| BCD VIEW VERIFIED 00000030 | 分割區與整張卡的讀取介面都通過 48 個磁區的比對。 |
| RAM BCD SECTORS | 檢查後從區塊介面讀取 RAM 版 BCD 的磁區次數，可能重複。 |
| P2 FIRST REL、P2 LAST REL | 相對於 MainOS 開頭的位置。FFFFFFFF 代表尚未讀取。前 64 次逐筆顯示，之後每 64 次更新，退出時再更新一次。 |
| MFT START HITS | 讀到 NTFS 主檔案表首磁區的次數。無法單靠此值確認核心啟動。 |
| WINLOAD HEADER / KERNEL HEADER | winload.efi 和 ntoskrnl.exe 的首磁區。 |
| SYSTEM HEADER / HAL HEADER | SYSTEM 登錄檔和 hal.dll 的首磁區。 |

請保留 ~/Downloads/M8-Lumia-v2 內的 M8-V2-SD.img 或 MainOS.img。腳本會先核對 MainOS 的 SHA-256，再從 NTFS 主檔案表定位檔案。若無法定位，仍可在 BCD 驗證通過後啟動。檔頭數值 1 表示讀到對應磁區且符合 MZ 或 regf，0 表示沒觀察到，2 表示簽名不符，FFFFFFFF 表示無可靠位置。預讀也可能命中。可離線執行 `python3 os370.py 15E55A`，將參數換成手機顯示的 P2 LAST REL，查看該磁區可能對應的檔案。

若出現 BCD RAM PLAN 錯誤、BCD VIEW FAILED、重設要求或 EBS OK，請拍下全螢幕。需要單獨比較上鍵的影響時，另一次開機才用 `bash m8.sh lumia-auto`。此模式沿用原始 BCD 和 FAT 模擬標記。

#### FAT 標記與變數對照

只有確認原檔不存在、且模擬目錄通過讀回檢查後，才允許指定的完整標記路徑寫入 RAM。上限為 4096 位元組，實際容量取決於可用叢集。重啟後內容消失。RAM MARK OPEN 表示取得控制代碼，RAM MARK BYTES 表示寫入後的長度。若出現 RAM GROW FAIL，請記錄旁邊的狀態碼。退出前要求重設時，部分協定資訊會改為顯示先前六次變數查詢的名稱和廠商 GUID 前八碼。最後一次查詢顯示在 VAR GET MISSES 下方。

VAR GET OK、VAR GET MISSES、VAR SIZE PROBES 分別統計成功、找不到和緩衝區太小的查詢。清單涵蓋這三種結果，最後顯示的名稱未必是失敗原因。SetupMode=1 和 SecureBoot=0 僅描述這套 RAM 韌體的狀態。手機的安全設定不變，也不產生 DeviceID。

腳本會先用 Python 3 讀取 ~/Downloads/M8-Lumia-v2 下的 M8-V2-SD.img。若不存在，改讀 EFIESP.img.partial。星號標示 BCD 預設項目，無法據此確定實際執行的項目。只有 lumia-view 會在找不到映像或 BCD 校驗不符時略過報告，繼續測試。單獨查看報告可執行 `bash m8.sh bcd`。

SPILL ABS LBA 表示沿用下一個磁區。RAM FAT CLUSTER 表示只在記憶體延伸目錄。FAT STEP 8 會在前 1024 個 FAT 磁區內尋找空閒叢集並核對副本。若失敗，請拍下完整畫面，保留原卡。FAT RAW READS 和 FAT FS READS 分別記錄外部區塊讀取與內部檔案查找命中模擬磁區的次數。若仍失敗，請拍下 FAT STEP、FAT REL LBA 和 SD ERROR。

### V3.0 重設對照

WIN EFI 實測顯示 RAM MARK CREATED、最後開檔成功，接著收到退出前冷重設請求。RESET CALLER VA 為 15506C3A，沒有附加資料。變數查詢最後一次未命中 DeviceID，GPT P2 IO 為零。這些紀錄無法單獨判定重設原因。

已用 V2.9 重現問題的手機先執行 `bash m8.sh lumia`。此模式也能建立下節的 RAM 標記。若仍顯示 RESET BEFORE EXIT，拍下整個畫面，手動回到 FASTBOOT USB，再執行 `bash m8.sh lumia-up`。第一次讀鍵時若沒有按鍵或待送輸入，韌體只會送一次上鍵，可能改變選單選項。兩次測試都不要按音量鍵。

* RESET CALLER VA 是重設呼叫的返回位址，RESET DATA BYTES 是資料長度。韌體記錄請求後停住，需手動重新開機。
* LAST LOCATE、HANDLE 或 OPEN FAIL 下方的 GUID A 到 D 依序組成最後一次失敗的協定識別碼。成功查詢不會清除舊紀錄。
* 退出前重設時，VAR GET MISSES 和 VAR SET UNSUPPORTED 下方各列出最後的變數名稱（最多 24 字元）和廠商 GUID 前八碼。查詢失敗可能只是選用功能，不能單憑這一列判定重設原因。

### 首次開機標記實驗

先用 `bash m8.sh efi`。只允許在 RAM 暫存 ESP 上缺少的 `\Windows\System32\boot\FirstBootPostFlash.Done`，最多 4096 位元組。檔案介面以外的讀取仍看到實體卡原貌。實體卡上的既有檔案不會被覆蓋。

若看到 `RAM MARK CREATED 00000000`，接著是重設要求，手動回到 HTC FASTBOOT USB，於同一目錄執行 `bash m8.sh resume`。它只會模擬一個空檔案，畫面會在首次查找時顯示 `RAM MARK SIMULATED`。若看到 `RAM MARK BYTES` 非零或標記已被其他行覆蓋，先拍照回報。此模式不會還原資料、保存進度或執行硬體重設。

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

這是 V3.0 `efi` 模式依程式碼整理的預期片段，省略重複輸出。第一輪 `m8-sd` 讀的是標準路徑，可能看到 `BOOTMGFW bytes` 為零。要看傳送 FD 之後，第二輪是否選到 Windows 目錄的檔案。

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
| `V3.8 WIN EFI` | 新入口的映像已載入，裝置路徑檢查通過，準備執行。 |
| `V3.8 BOOTARM` | 這次走原本的入口。使用 BLT 時也會顯示同一行。 |
| `SD ERROR` | 0 表示尚未記錄讀卡錯誤。非零時拍下錯誤碼和 `LAST ABS LBA`。 |
| `BCD FILE READS` 與 `BCD SECTORS` | 程式可直接讀取磁區。檔案讀取為零時，也可能已讀取 BCD 所在磁區。 |
| `MAINOS SECTORS` | 第二分割區的累計讀取量，包含重讀。非零表示已存取該區，無法單獨證明核心已執行。 |
| `RW LOOKUP`、`CREATE LOOKUP` | 最近一次要求讀寫或建立檔案時的查找結果。0 表示找到，8000000E 表示找不到。此欄會被後續記憶體表查詢覆蓋。寫入仍被拒絕。 |
| `RESET BEFORE EXIT` 或 `RESET AFTER EXIT` | 退出事件之前或之後收到重設要求。右側是類型，下行是呼叫者給的狀態碼。0 也可能伴隨重設。拍照後手動重啟。 |
| `V3.8 EBS OK` | 舊版的 `EBS RETURN OK`。開機服務已退出，後續畫面可能不再更新。 |
| `RT BAD MASK` | 0 表示 14 個函式入口及 4 個資料指標通過 Runtime 記憶體範圍檢查。`FFFFFFFF` 表示無法比對。其餘值請保留。 |

### 3　其他模式的頂部短色塊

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
| 停在 `V3.8 EBS OK` | 記錄 `RT BAD MASK` 和所有色塊，與 `probe` 結果比對。V2.6 的兩條入口都曾停在這裡。 |
| 兩列色塊下方左側短紅條 | 韌體可能收到重設請求。沒有實作硬體重設，請手動重啟。虛擬位址切換後不再畫這條。 |

回報時請附上版本、啟動指令、最後一段終端輸出及手機全螢幕照片。公開前請遮住序號、IMEI 和個人路徑。
