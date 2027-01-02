**繁體中文** · [English](en/INSTALL.md)　/　[專案首頁](../README.md)　/　[開機演示](DEMO.md)　/　[版本紀錄](../CHANGELOG.md)

# 從 Mac 暫時啟動 HTC One M8

這套流程會在 RAM 執行實驗韌體。已有可用的 RM-1045 V2 測試卡，直接從第 1 節開始。只有第一次準備新卡才需要文末的映像步驟。

> [!WARNING]
> 請先備份手機與卡片資料。只在能自行進入原廠 FASTBOOT USB、已允許暫時開機且可復原的測試機上操作。不要把 ROM、FD 或開機映像刷入手機。這套流程不驗證外部 EFI 簽章，請使用可信的測試媒體。

## 1　確認機型與測試包

1. 在 Mac 上準備 Bash、`shasum` 和 Android SDK Platform-Tools 的 `fastboot`。製作映像另需 Python 3。
2. 到 [M8 建置頁](https://github.com/AsungLee/HTC-M8-UEFi/actions/workflows/m8-uefi-v100.yml)，開啟成功的 **HTC M8 UEFI V3.8.0-dev**，選擇提交 `590e9340`（[執行編號 53243809505](https://github.com/AsungLee/HTC-M8-UEFi/actions/runs/53243809505)）的成品，在 Artifacts 下載並解壓縮。若成品已到期，維護者可在相同版本的分支使用 **Run workflow** 重新建置。請勿混用不同建置的檔案。
3. 關機後插入測試卡。從 HTC 開機選單選擇 **FASTBOOT**，以 USB 連到 Mac。螢幕應顯示 **FASTBOOT USB**。只接一台測試機。
4. 在終端機確認裝置。若第一行列出多台裝置，先拔掉其他裝置。

```bash
fastboot devices
fastboot getvar product
fastboot getvar modelid
```

這版只接受 `product` 為 `m8_ul`、`modelid` 為 `0P6B11000` 的 Android 版 M8。若顯示 `LK2ND_MSM8974`，手機已在第二階段，先回到原廠 FASTBOOT USB。

## 2　先檢查 UEFI 交接

```bash
cd ~/Downloads/HTC-M8-UEFI-V3.8.0-dev &&
shasum -a 256 -c SHA256SUMS.txt &&
bash m8.sh probe
```

`m8.sh` 會校驗兩個韌體檔和五個腳本，確認機型，在 RAM 啟動載入器。USB 會重新列舉一次。腳本辨識到第二階段後，再檢查記憶體、顯示、卡片和 BCD，並傳送配對的 FD。使用電腦當下的 UTC 時間初始化時鐘。

畫面顯示 `M8 V3.8 RT PROBE` 時，執行的是韌體內建程式。它會檢查記憶體表、退出開機服務、讀取時間、使用相同實體與虛擬位址呼叫 `SetVirtualAddressMap`，再次讀取時間並查詢一個不存在的變數。這一輪不執行卡上的 Windows 程式。

- 若出現 `PROBE PASS`，拍下畫面，手動重新啟動並回到 HTC **FASTBOOT USB**。在同一目錄執行下方的 Windows 測試。
- 若出現 `PROBE STOP`，或停在某行 `ENTER`，先拍下完整畫面和數值，對照[故障說明](DEMO.md)。請勿重寫卡片。

```bash
bash m8.sh efi
```

`efi` 使用卡上現有的 `\Windows\Boot\EFI\BOOTMGFW.EFI`。透過 UEFI 的 `LoadImage` 和 `StartImage` 執行，保留實際的裝置與檔案路徑。檔案缺失或內容不符就停止，沒有自動切換到另一份 EFI。

看到 USB 即將斷線的訊息後，請看[手機畫面判讀](DEMO.md)。此時不必重插 USB，也不要再執行 `fastboot stage`。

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

已用 V2.9 重現問題的手機先執行 `bash m8.sh lumia`。此模式也能建立下節的 RAM 標記。若仍顯示 RESET BEFORE EXIT，拍下整個畫面，手動回到 FASTBOOT USB，再執行 `bash m8.sh lumia-up`。第一次讀鍵時若沒有按鍵或待送輸入，韌體只會送一次上鍵，可能改變選單選項。兩次測試都不要按音量鍵。

* RESET CALLER VA 是重設呼叫的返回位址，RESET DATA BYTES 是資料長度。韌體記錄請求後停住，需手動重新開機。
* LAST LOCATE、HANDLE 或 OPEN FAIL 下方的 GUID A 到 D 依序組成最後一次失敗的協定識別碼。成功查詢不會清除舊紀錄。
* 退出前重設時，VAR GET MISSES 和 VAR SET UNSUPPORTED 下方各列出最後的變數名稱（最多 24 字元）和廠商 GUID 前八碼。查詢失敗可能只是選用功能，不能單憑這一列判定重設原因。

### 首次開機標記實驗

先用 `bash m8.sh efi`。只允許在 RAM 暫存 ESP 上缺少的 `\Windows\System32\boot\FirstBootPostFlash.Done`，最多 4096 位元組。檔案介面以外的讀取仍看到實體卡原貌。實體卡上的既有檔案不會被覆蓋。

若看到 `RAM MARK CREATED 00000000`，接著是重設要求，手動回到 HTC FASTBOOT USB，於同一目錄執行 `bash m8.sh resume`。它只會模擬一個空檔案，畫面會在首次查找時顯示 `RAM MARK SIMULATED`。若看到 `RAM MARK BYTES` 非零或標記已被其他行覆蓋，先拍照回報。此模式不會還原資料、保存進度或執行硬體重設。

## 3　同一張卡交叉測試

每次只執行一種模式。要切換模式，先讓手機重新回到原廠 FASTBOOT USB。保留相同卡片、測試包和供電方式。

| 目的 | 在解壓目錄執行 |
|---|---|
| 比對原本的 BOOTARM 路徑 | `bash m8.sh lumia` |
| 比對 BOOTARM 的純 BLT 顯示 | `bash m8.sh lumia-blt` |

舊版的 `ms` 會尋找 `\EFI\Microsoft\Boot\bootmgfw.efi`。這份 RM-1045 ESP 在該位置沒有此檔案。請保留原始目錄，不必更名或複製它。

## 初次製卡才需要的步驟

本專案使用同平台 Lumia RM-1045 的特定測試資料，作業系統由測試者自行準備。以下工具只接受兩個已擷取的分割區映像，無法直接讀取 FFU 或 HTC NBH。

先將這兩個檔案放進 `~/Downloads/M8-Lumia-v2/`。請保留副檔名。確認有至少 3 GB 額外可用空間，且未放入同名輸出檔。

| 檔案 | 位元組 | 預期 SHA-256 |
|---|---:|---|
| `EFIESP.img.partial` | 33,554,432 | `7cd8a47c425d53d5ca455096844e9ef40e4b16868f7e9caf1c5ef07b3fa31904` |
| `MainOS.img` | 2,753,560,576 | `cf87529ecf9f9db106a5da9fc0a37ac645f00b2486e54a33bbc1455abde00de7` |

```bash
cd ~/Downloads/HTC-M8-UEFI-V3.8.0-dev &&
shasum -a 256 -c SHA256SUMS.txt &&
bash m8.sh prepare
```

成功時會在輸入檔旁產生 `M8-V2-SD.img`，大小為 **2,887,778,304 bytes**。工具轉換 ESP 至 FAT32，複製 MainOS 後讀回比對。這一步只建立本機檔案。

若確實要製作新卡，先執行 `diskutil list external physical`，以拔插前後的清單、容量和讀卡機名稱核對目標。使用可寫入整碟原始映像且支援讀回驗證的工具，選取上述映像和專用的空白 microSD，確認後才進行寫入。**這會覆蓋整張卡的分割表和資料。** 不要沿用別人的磁碟編號，不要選到內建硬碟。完成驗證後安全退出。若 macOS 提示初始化無法辨識的分割區，選擇忽略。

實體卡保留 MBR。第一分割區是 FAT32，起始 LBA 184320。第二分割區是 NTFS，起始 LBA 262144。請勿調整大小或轉換分割表，UEFI 會在記憶體中提供 BCD 所需的 GPT 視圖。
