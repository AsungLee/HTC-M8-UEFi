**繁體中文** · [English](docs/en/README.md)

![HTC One M8 UEFI，ARM32 開機交接畫面示意](docs/assets/m8.svg)

# HTC One M8 UEFI

在 Android 版 HTC One M8 上，從 microSD 載入 Windows Phone 8.1 的開機程式。這個專案保留手機原本的開機選單，透過 USB 暫時載入 ARM32 UEFI，記錄從讀卡到作業系統接手之間的每一步。

**[取得測試包](https://github.com/AsungLee/HTC-M8-UEFi/actions/workflows/m8-uefi-v100.yml)　·　[安裝與啟動](docs/INSTALL.md)　·　[開機演示與故障對照](docs/DEMO.md)　·　[版本紀錄](CHANGELOG.md)　·　[歷史建置](docs/BUILDS.md)**

> [!IMPORTANT]
> **目前已在實機讀取 MainOS，並看到 `EBS RETURN OK`。** 這代表 UEFI 開機服務已成功退出。尚未確認 Windows 核心啟動或鎖定畫面出現。封面依實機讀數繪製，屬於示意圖。

## V3.8.0-dev 的新測試

V3.7 實機四個 HEADER 均為 1，MainOS 共讀取 41,457 個磁區，SD ERROR 為零，最後顯示 EBS OK。沿用原卡，回到 FASTBOOT USB，放開音量鍵，執行 `bash m8.sh handoff`。這次額外請求在 UEFI 執行階段保留畫面記憶體對應，方便追蹤位址轉換。若要對照，可在另一次開機使用 `bash m8.sh winload`。兩者都不能單靠讀檔結果判定核心已啟動。

| 啟動方式 | 程式來源 | 手機上的識別字 |
|---|---|---|
| `bash m8.sh handoff` | 沿用 winload，追蹤執行階段位址切換 | `V3.8 HANDOFF` |
| `bash m8.sh winload` | BOOTARM 使用 RAM 內的 BCD 選取現有 OS 項目 | `V3.8 WIN PLAN` |
| `bash m8.sh lumia-auto` | FAT 標記對照，不模擬按鍵 | `V3.8 FAT AUTO` |
| `bash m8.sh probe` | 韌體內建的 M8Probe | `M8 V3.8 RT PROBE` |
| `bash m8.sh efi` | `\Windows\Boot\EFI\BOOTMGFW.EFI` | `V3.8 WIN EFI` |
| `bash m8.sh resume` | 同一 EFI，模擬 RAM 空標記 | `V3.8 WIN EFI` |
| `bash m8.sh lumia` | `\EFI\BOOT\BOOTARM.EFI` | `V3.8 BOOTARM` |
| `bash m8.sh lumia-up` | 同上，首次讀鍵若閒置送一次上鍵 | `V3.8 UP TEST` |
| `bash m8.sh lumia-next` | 僅檔案介面 | `V3.8 UP RESUME` |
| `bash m8.sh lumia-view` | FAT 目錄模擬 | `V3.8 FAT VIEW` |
| `bash m8.sh lumia-blt` | 同上，改用 BLT 繪圖 | `V3.8 BOOTARM` |

**首次測試先跑一次 `probe`。** 測試會停在 `PROBE PASS` 或 `PROBE STOP`。通過後手動回到 HTC FASTBOOT USB，再選 `lumia`。V3.8 尚待實機測試。

## 已有測試卡

適用於 `m8_ul`、MID `0P6B11000`，且可執行 `fastboot boot` 的手機。插入先前驗證過的 RM-1045 測試卡，回到 HTC **FASTBOOT USB**，接上唯一一台手機。將 V3.8 的 Actions 成品解壓到下載目錄後執行一次。

```bash
cd ~/Downloads/HTC-M8-UEFI-V3.8.0-dev &&
bash m8.sh probe
```

腳本會先驗證七個檔案，再檢查裝置與卡片。USB 斷線後請拍攝完整畫面，保留頂端所有色塊及測試結果。首次準備卡片請先讀[安裝指南](docs/INSTALL.md)。

## 實機進度

| 里程碑 | 已觀察到的結果 |
|---|---|
| 輸入與顯示 | 音量鍵可用。1080 × 1920 面板能顯示 RGB565 色帶及文字。 |
| ARM32 韌體 | 由 RAM 執行平台啟動程式，進入 DXE 並提供 GOP。 |
| 系統讀取 | 使用 Lumia RM-1045 的測試資料，從 FAT32 讀取 BCD，從第二分割區讀取 MainOS 磁區。 |
| 交接 | V2.1 曾在退出時發生 Data Abort。自 V2.2 起觀察到成功返回。 |
| 下一個驗證點 | 核對四個檔頭的讀取結果和交接後的色塊。 |

## 這份韌體的限制

開機腳本不執行 `flash` 或 `erase`。UEFI 提供唯讀磁碟介面，並在開機服務期間呈現虛擬 GPT。交接後，系統仍需自行支援實體儲存控制器、螢幕和其他硬體。測試卡的原始分割表仍為 MBR。完整硬體支援、持久變數和系統啟動均未驗證。

本專案不提供 Windows 系統或原廠 ROM。請先備份資料，只使用來源可信的檔案。CRC 能偵測內容不符，這條啟動路徑沒有驗證 EFI 數位簽章。

## 開發與致謝

M8 的[建置工作流程](.github/workflows/m8-uefi-v100.yml)包含平台修改、UEFI 模組、啟動腳本及打包步驟。[備份工作流程](.github/workflows/m8-source-backup.yml)可建立 Git 封存並驗證還原。

在 Linux x86-64 上安裝 GCC 與 Python 3 後，可在專案根目錄執行 [M8Probe 主機測試](tests/test_m8_probe.py)。參數是包含 `M8Pkg` 的解壓目錄。測試使用模擬的 UEFI 服務，涵蓋金鑰重試、無效記憶體描述、CRC 錯誤與服務失敗。

```bash
python3 tests/test_m8_probe.py ~/Downloads/HTC-M8-UEFI-V3.8.0-dev
python3 tests/test_m8_open.py ~/Downloads/HTC-M8-UEFI-V3.8.0-dev
python3 tests/test_m8_reset.py ~/Downloads/HTC-M8-UEFI-V3.8.0-dev
python3 tests/test_m8_view.py ~/Downloads/HTC-M8-UEFI-V3.8.0-dev
python3 tests/test_m8_bcd.py ~/Downloads/HTC-M8-UEFI-V3.8.0-dev
python3 tests/test_m8_win.py ~/Downloads/HTC-M8-UEFI-V3.8.0-dev
python3 tests/test_m8_os.py ~/Downloads/HTC-M8-UEFI-V3.8.0-dev
python3 tests/test_m8_handoff.py ~/Downloads/HTC-M8-UEFI-V3.8.0-dev
```

由 [AsungLee](https://github.com/AsungLee) 維護。啟動層採用並修改 [lk2nd 0.16.0](https://github.com/msm8916-mainline/lk2nd/tree/0.16.0)，參考其硬體初始化與啟動設計。感謝 Little Kernel、Qualcomm、lk2nd 與 [TianoCore EDK II](https://github.com/tianocore/edk2/tree/edk2-stable202002) 的貢獻者。保留[基礎程式授權](LICENSE)、[lk2nd 授權](lk2nd/LICENSE)及各來源檔案中的著作權聲明。
