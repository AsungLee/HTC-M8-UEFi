**繁體中文** · [English](docs/en/CHANGELOG.md)

# HTC One M8 UEFI 版本紀錄

由新到舊排列。版本連結指向當時的 Git 提交。表中的實機結果來自專案測試紀錄，GitHub Actions 的建置和模擬測試不代表實機通過。V1 與 V2 均為開發版。

## V3.x

| 版本 | 功能 | 問題、處理與驗證 | 介面與觀察點 |
|---|---|---|---|
| [V3.8.0](https://github.com/AsungLee/HTC-M8-UEFi/commit/590e9340447a3a3e8afd0dfa9dfec09a7f0e3925) | 新增 handoff，請求執行階段 MMIO，於通知時轉換顯示位址。 | 改善長格式頁表及轉換後的追蹤。驗證位址後才嘗試繪製色塊。待實測。 | 原選單與 winload 保留。新增四排色塊和 RT FB MAP。 |
| [V3.7.0](https://github.com/AsungLee/HTC-M8-UEFi/commit/3332c5a4de406a1d7dfadbf77520f03a0231149b) | 透過 NTFS 主檔案表定位四個 Windows 檔頭，在唯讀區塊介面記錄讀取。 | ACPI 標示 GICv2 並核對各表校驗和。實機四個檔頭均為 1，顯示 EBS OK。沒有觀察到位址轉換色塊。 | 選單不變，退出時顯示四個 HEADER，並更新最後磁區。 |
| [V3.6.0](https://github.com/AsungLee/HTC-M8-UEFi/commit/d96cebf800b32e081f4073e82c6796965f3fe520) | 新增 winload，只在 RAM 將一次性啟動項目改為既有預設載入器。 | 核對 48 個 BCD 磁區的兩種讀取方式。實機出現 EBS OK，MainOS 讀取 A1F1，SD ERROR 為零。仍未確認核心啟動。 | 選單不變，新增 WIN PLAN、FAT AUTO、MainOS 相對磁區與 MFT 計數。 |
| [V3.5.0](https://github.com/AsungLee/HTC-M8-UEFi/commit/08246d357ba3154855c2ab254aa1cc5d870d3e8b) | 支援讀取及列舉 SetupMode 和 SecureBoot，新增離線 BCD 報告。 | 修正所有變數一律回報找不到的問題。實機兩次查詢成功、六次找不到，仍從 15567C3A 要求冷重設。 | 保留選單，分開顯示成功、查無變數與緩衝區不足次數。 |
| [V3.4.0](https://github.com/AsungLee/HTC-M8-UEFi/commit/ef6681465b34007528c1e55c00cd07e594965baf) | 模擬標記支援 RAM 寫入，同步 FAT 資料、目錄和叢集鏈。 | 修正 lumia-view 誤將模擬檔案當作實體唯讀檔案的問題。實機已成功開檔，仍在退出前要求冷重設。 | 保留選單，重設時顯示最近七次變數讀取。 |
| [V3.3.0](https://github.com/AsungLee/HTC-M8-UEFi/commit/deaa8996ce6818bedc638cfa4fda5a1378b2fcf0) | 支援目錄跨磁區及 RAM 叢集延伸。 | 修正同一磁區不足四格時過早回報 8000000B。實機目錄建立成功，開檔回傳 80000008。 | 新增 SPILL ABS LBA 和 RAM FAT CLUSTER。 |
| [V3.2.0](https://github.com/AsungLee/HTC-M8-UEFi/commit/66f274b60a86d10eacfeaa0a572eb02d42010e56) | 建立 RAM 目錄前先驗證 SDCC2。 | V3.1 的 lumia-view 在相對磁區 21B 失敗，lumia-next 已模擬標記但仍要求退出前重設。V3.2 讀卡成功，停於 FAT STEP 6。 | 新增 FAT STEP 和兩種磁區計數，前端選單不變。 |
| [V3.1.0](https://github.com/AsungLee/HTC-M8-UEFi/commit/474913690d8413138d723673663decb6e876d173) | 比較檔案與 FAT 目錄的空標記。 | V3.0 上鍵測試仍在退出前要求重設。V3.1 模擬目錄僅在 RAM 生效。 | 原選單不變，新增 UP RESUME、FAT VIEW。 |
| [V3.0.0](https://github.com/AsungLee/HTC-M8-UEFi/commit/cc00ee97ac08ff005546e4e392c69999f36f65ba) | BOOTARM 加入 RAM 標記和可選的單次上鍵測試。 | 修正 lumia 未啟用標記的問題，實體卡維持唯讀。WIN EFI 實測已建立標記，仍在退出前要求冷重設。 | 保留原選單，新增重設返回位址、協定 GUID 和變數查詢紀錄。 |

## V2.x

| 版本 | 功能 | 問題、處理與驗證 | 介面與觀察點 |
|---|---|---|---|
| [V2.9.0](https://github.com/AsungLee/HTC-M8-UEFi/commit/7f47d84895c9e90c171585ea02c468ee534e966e) | 新增首次開機標記的 4 KiB RAM 暫存及空檔案對照模式。 | 修正長路徑中段被計數器覆蓋的問題。BOOTARM 開檔回傳 80000008，WIN EFI 模擬空標記後仍要求重設。 | 選單不變，新增 RAM MARK 提示和 resume 指令。 |
| [V2.8.0](https://github.com/AsungLee/HTC-M8-UEFi/commit/d78bf2fbd4d0aa204ea23e601408cd2bb2899362) | 讀寫開檔先查找目標。暫時取得的唯讀控制代碼立即關閉。 | 區分找不到檔案與寫入保護。保留儲存裝置唯讀及手動重啟。實機顯示 CREATE LOOKUP 8000000E、開檔 80000008 和退出前冷重設。 | 新增 RW LOOKUP、CREATE LOOKUP、重設時機、類型與狀態。 |
| [V2.7.0](https://github.com/AsungLee/HTC-M8-UEFi/commit/07940751ef668e160925596b73f080e11bf3ed70) | 將四個服務入口移到 Runtime 記憶體，移除三個暫時的 DXE 函式替換，提供韌體廠商欄位及獨立交接測試。 | 兩條 Windows 路徑共用這些服務。高位單調計數與韌體膠囊服務仍不支援，重設請求會停機等候手動重啟。主機測試通過。WIN EFI 實機出現紅色重設標記，最後開檔狀態為 80000008，原因尚待確認。 | 選單不變。新增 `probe`、`RT BAD MASK` 及 `V2.7 EBS OK`。 |
| [V2.6.0](https://github.com/AsungLee/HTC-M8-UEFi/commit/79af35c2997a746ecd5cef4ce0f6afe95d43d5ef) | 新增 `efi` 入口。以機型和 MID 取代固定序號，隨包附上修改後的啟動程式原始碼。 | 主機拒絕 CRC 不符的 EFI。新增測試曾在舊建置環境失敗，改用明確的 ASCII 範圍後，三種模式與三種攔截測試全部通過。實機回報兩個入口都停在 `EBS RETURN OK`，沒有新的畫面。 | 原選單不變。新模式顯示 V2.6 WIN EFI，舊路徑仍可用。 |
| [V2.5.0](https://github.com/AsungLee/HTC-M8-UEFi/commit/76b9bdee48ad2fc5bca9caa1535a8a8bb81c5713) | 加入 Runtime 時鐘、空變數查詢和退出事件追蹤。 | 建置成功。時鐘換算通過主機測試，尚無實機結果。沒有持久變數。 | 第二列左白為退出事件、中黃為時間、右紫為變數查詢。 |
| [V2.4.0](https://github.com/AsungLee/HTC-M8-UEFi/commit/6398e96627efa0882dfcdd3abbbc000744ab9868) | 公開 RGB565 framebuffer，保留 BLT 模式。 | 兩種模式均通過 EBS，未見虛擬位址標記。無法僅據此判斷核心停止。 | GOP FB BASE、第一列藍黃綠小格，新增 lumia-blt。 |
| [V2.3.0](https://github.com/AsungLee/HTC-M8-UEFi/commit/3046566c501907c1527281ff7c3e822d68be00b4) | 增加 RuntimeDxe、512 MiB 範圍檢查和單核 ACPI 基本表。 | 實機交接前可用 457 MiB，仍未確認交接後進度。 | 新增 ACPI INSTALLED、RT CODE PAGES、FREE MIB。 |
| [V2.2.0](https://github.com/AsungLee/HTC-M8-UEFi/commit/5f7038d1112293eeb12e5dbeaa0b9fd2c1914af1) | 處理缺席的計時器與 CPU 協定，中斷停用加入 ARM 路徑。 | 前一版交接異常未再重現，實機回傳 0。核心是否啟動未知。 | 新增 EBS RETURN OK、EBS FAILED 和 DXE EXIT KEY。 |
| [V2.1.0](https://github.com/AsungLee/HTC-M8-UEFi/commit/540f62e10cb6ca8ca0674735802acf1c45ae5b39) | 讓原卡在 UEFI 期間呈現與 BCD 相符的虛擬 GPT。 | 開始讀取 MainOS，ExitBootServices 期間發生 Data Abort，DFAR 為 4。 | 新增 GPT P2 IO，實機出現紅色異常帶。 |
| [V2.0.0](https://github.com/AsungLee/HTC-M8-UEFi/commit/011a02f5b9ede7463a2ea935376d143a3cb64485) | 導入 RM-1045 測試映像、FAT32 ESP 和 NTFS MainOS。 | P2 已註冊但照片未見 MainOS 讀取，追查 BCD 所指的磁碟識別碼。 | 新增 prepare、lumia，區分 ESP FILES 與 MAINOS SECTORS。 |

## V1.x

| 版本 | 功能 | 問題、處理與驗證 | 介面與觀察點 |
|---|---|---|---|
| [V1.9.0](https://github.com/AsungLee/HTC-M8-UEFi/commit/aeded1a3e8ee8c8630f93f8602febbbc5467c97b) | 比對多個電信版本的 W6A 區塊。 | 多來源分析未證實完整 HTC MainOS，保留失敗清單。 | 新增 M8-audit.json，前端選單沿用。 |
| [V1.8.0](https://github.com/AsungLee/HTC-M8-UEFi/commit/6a76757dacf9899a334b73325c2406368fe340b2) | 比對 NTFS 主副開機磁區並檢查 MFT。 | 辨識可讀範圍，不能以檔名清單保證資料完整。 | 新增 MainOS-files.csv，前端選單沿用。 |
| [V1.7.0](https://github.com/AsungLee/HTC-M8-UEFi/commit/54b5778de19cc75cf001778c4f26790591e58e26) | 將第二分割區公開成唯讀 Block I/O，加入離線 MainOS 工具。 | 修正容器偏移與長度判定。實測仍有缺塊，拒絕輸出不完整映像。 | P2 NTFS IO 與終端解碼進度。保留兩次成品。 |
| [V1.6.0](https://github.com/AsungLee/HTC-M8-UEFi/commit/4907feb0375ee80e33a16aeb0d1b047f79d9e0c0) | 加入 Microsoft 路徑、作業系統檔案探測及 Mac 啟動腳本。 | 原卡兩份 EFI 相同，只有 EFI 檔不足以啟動完整系統。 | m8.sh、OS FILES 與 PROBE ERRORS。 |
| [V1.5.2](https://github.com/AsungLee/HTC-M8-UEFi/commit/65ba6c346d86524e6502488e22b34764c81353f4) | Mac UTC 搭配 ARM 計數器。 | GetTime 成功，仍無法證實後續核心執行。 | 顯示 GET TIME OK。 |
| [V1.5.1](https://github.com/AsungLee/HTC-M8-UEFi/commit/eb2a28a702d1dc27e4f3b97def3d4716083b0994) | 記錄呼叫來源、回傳值與即時 SD 完成位置。 | 實機顯示時間查詢未成功，下一版加入主機時間。 | 上方新增即時呼叫列。 |
| [V1.5.0](https://github.com/AsungLee/HTC-M8-UEFi/commit/80dd24ce9a56764423cee664a3b7a040b5af2041) | 追蹤 BCD 磁區、讀鍵、等待及計時器。 | 畫面停在 START PENDING，僅靠最後一筆紀錄無法定位。 | 改用固定欄位，分開顯示檔案與區塊讀取。 |
| [V1.4.0](https://github.com/AsungLee/HTC-M8-UEFi/commit/e8efb6236044a25abc44da6d4e441158c3206f01) | 加入鍵盤輸入、即時 SDCC2 PIO、Disk I/O 和 FAT 路徑。 | 補齊 TimerLib 宣告，修正 MicroSecondDelay 型別衝突。 | 顯示協定開啟紀錄與讀鍵結果。 |
| [V1.3.0](https://github.com/AsungLee/HTC-M8-UEFi/commit/f8501e9cf09a115c9ff4de5fb7e0d6e3b6ae4762) | 加入整碟和分割區裝置路徑、擴大快取。 | 實機仍見 DFAR 4、區塊未命中和異常。 | 增加影像位移、R0–R3、最後未命中 LBA。 |
| [V1.2.0](https://github.com/AsungLee/HTC-M8-UEFi/commit/f9f84748f2c8e9cfd4a51bf6556d6c874c32cadf) | 加入 ARM 例外向量、文字輸出和服務追蹤。 | 修正 SimpleTextOut Mode 指標型別建置錯誤。實機曾見 0xc0000225 及 Data Abort。 | 顯示 Windows Boot Manager 訊息、PC 和 fault registers。 |
| [V1.1.1](https://github.com/AsungLee/HTC-M8-UEFi/commit/2c85ef1d12a499f1da7c2135d38a9bb13a1085bf) | 用 VFAT 長檔名解析 Microsoft 目錄。 | 實機通過 BCD 表頭和長度檢查，Loader 後續狀態待追。 | 顯示目錄叢集、LOAD IMAGE、DEVICE MATCH。 |
| [V1.1.0](https://github.com/AsungLee/HTC-M8-UEFi/commit/0428aaa5d144f5a785c7eb2d1ea08a6f53d55e38) | 加入 EFI 與 BCD 唯讀快照。 | 曾混用兩版 FD，改用同包後又遇到 Microsoft 目錄查找失敗。 | 分開顯示映像校驗和 BCD 錯誤。 |
| [V1.0.1](https://github.com/AsungLee/HTC-M8-UEFi/commit/abf7ba664b67b54f49885ba440cc20854f8c3eaa) | 獨立初始化 SDCC2，採用 4-bit 讀卡。 | hd2 缺席時主動探測，實機讀到 ARM32 EFI。 | 列出容量、長度和 CRC。 |
| [V1.0.0](https://github.com/AsungLee/HTC-M8-UEFi/commit/c684f6af4788ef45453fb227705c93e61d028425) | 由 FAT32 讀取 BOOTARM.EFI，嘗試 LoadImage 和 StartImage。 | 插卡後仍出現 SD device not registered，下一版改探測控制器。 | 新增 m8-sd 與讀卡狀態。 |

## V0.x

| 版本 | 功能 | 問題、處理與驗證 | 介面與觀察點 |
|---|---|---|---|
| [V0.3.5](https://github.com/AsungLee/HTC-M8-UEFi/commit/e98ae3dd0b3f4cfd21db0ecb5c3e194c16b6a0e7) | 原生 SEC、DXE、GOP 與 RAM 交接。 | 首次驗證誤判 GenFv 入口，修正 ARM B／BL 和 SEC TE 入口檢查。 | 新增 m8-info、m8-start 與分段色帶。 |
| [V0.3.1](https://github.com/AsungLee/HTC-M8-UEFi/commit/40ac9fa48029a9e4d63c8610f1ae839292e2ed0a) | 縮減依賴並完成 ArmVirtQemu ARM 建置。 | 避開不需要的測試子模組。QEMU_EFI.fd 只供參照。 | 輸出參照 FD、EFI 模組和平台資料。 |
| [V0.3.0](https://github.com/AsungLee/HTC-M8-UEFi/commit/93c90e9c1a73774f47d162ef00a3a84de9414859) | 嘗試建立 EDK II ARM32 參照環境。 | cmocka 指定提交無法取得，另一次取消。沒有可下載韌體。 | 只到建置紀錄。 |
| [V0.2.2](https://github.com/AsungLee/HTC-M8-UEFi/commit/2310a6da1d6b96f88b2439edeb90f541d8088d2e) | 短暫關閉 MMU，再驗證復原。 | 曾出現 CONFIRM 參數格式不符。調整傳參後實機通過，後續版本也調整解析。 | mmu-off-test 顯示前後控制暫存器。 |
| [V0.2.1](https://github.com/AsungLee/HTC-M8-UEFi/commit/2310a6da1d6b96f88b2439edeb90f541d8088d2e) | 分析 MMU、快取和 VA／PA 對應。 | 與 0.2.2 合併交付，沒有獨立成品。 | 新增 mmu-info、map-check、cache-info、identity-test。 |
| [V0.2.0](https://github.com/AsungLee/HTC-M8-UEFi/commit/deefd95f76c3d2ddea0682becec208167b6f1b14) | 讀取 CPU 狀態、測試獨立堆疊與交接。 | 核對 SP、SCTLR 和中斷狀態復原。 | 新增 cpu-info、stack-test、handoff-test。 |
| [V0.1.2](https://github.com/AsungLee/HTC-M8-UEFi/commit/0408e963ec638594b5095bda112a531ce7a63aae) | 將 RGB565 色帶寫入畫面。 | 寫入成功仍需確認面板更新，配合自動刷新。 | 實機可見彩色橫條。 |
| [V0.1.1](https://github.com/AsungLee/HTC-M8-UEFi/commit/9151d59e6a7a72b0555be3be882adddf8aeadacf) | ARM32 程式接收畫面參數並交還控制權。 | 驗證 magic、像素數及返回值。 | oem boot-uefi 回報執行和返回狀態。 |
| [V0.1.0](https://github.com/AsungLee/HTC-M8-UEFi/commit/d0624740b391ad89c892709a628f56877fd3e43b) | 取得開機程式提供的 framebuffer 資訊。 | Recovery 和開機階段的位址與像素格式不同，改讀當下參數。 | oem uefi-info 顯示 1080×1920、16 bpp、2160 bytes/行。 |
| [V0.0.5](https://github.com/AsungLee/HTC-M8-UEFi/commit/37fb275e92767b197133922c68c3e86e803ead7f) | 改用 ChipIdea USB 控制器。 | 實機 fastboot 曾需重插，修改後連續 30 次查詢 version 成功。 | 主要變化是 USB 行為，此版仍含 GPIO 診斷程式。 |
| [V0.0.4](https://github.com/AsungLee/HTC-M8-UEFi/commit/2fd49aba31400311c4dcb59a9a1f8109a110f966) | 設定上拉輸入與低電位有效。 | 修正音量鍵對應，28 為上，27 為下。 | 實體鍵可操作原選單。 |
| [V0.0.3](https://github.com/AsungLee/HTC-M8-UEFi/commit/8ea2dcfd239df632fffdbd4a35d04b8a718d157e) | 直接採樣 GPIO 27 和 28。 | 釐清實機按鍵電位，按下由 1 變 0。 | 顯示兩個 GPIO 的即時值。 |
| [V0.0.2](https://github.com/AsungLee/HTC-M8-UEFi/commit/14a09b06638413dcb97a433e3489bd0b13b393b6) | 優先匹配裝置樹的 htc,m8。 | 通用匹配不足，加入精確節點查找。 | 沿用既有開機選單。 |
| [V0.0.1](https://github.com/AsungLee/HTC-M8-UEFi/commit/266b8fed92b8cc1115fc72ebf50ba6ce4cc9c624) | 建立 MSM8974 交叉編譯與映像輸出。 | 先缺少 stdio.h，再遇到依賴安裝失敗。補上 libc6-dev 並調整 Debian 套件來源。 | Actions 可取得開機映像，尚無 M8 專屬畫面。 |
