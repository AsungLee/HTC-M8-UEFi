[繁體中文](../INSTALL.md) · **English**　/　[Project home](README.md) · [Boot demo](DEMO.md) · [Changelog](CHANGELOG.md)

# Boot the HTC One M8 from a Mac

This procedure runs experimental firmware in RAM. If you already have a working RM-1045 V2 test card, start with step 1. If you need a new card, follow [Prepare a test card](#prepare-a-test-card) first.

> [!WARNING]
> Back up the phone and microSD card. Use a test phone that supports temporary boot and that you can recover through the original HTC **FASTBOOT USB** menu. Do not flash a ROM, firmware device image (FD), or boot image to the phone. Use trusted media because this boot path does not verify external EFI signatures.

## 1. Check the phone and the test package

1. On the Mac, have Bash, `shasum`, and `fastboot` from Android SDK Platform-Tools ready. Creating a card image also requires Python 3.
2. Open the [M8 build workflow](https://github.com/AsungLee/HTC-M8-UEFi/actions/workflows/m8-uefi-v100.yml). Choose the successful **HTC M8 UEFI V3.8.0-dev** [run 53243809505](https://github.com/AsungLee/HTC-M8-UEFi/actions/runs/53243809505) for commit `590e9340`. Download the ZIP under **Artifacts** and extract it into Downloads. If the artifact expires, a maintainer can use **Run workflow** on a branch at that revision. Keep all files from the same build together.
3. With the phone powered off, insert the card. Select **FASTBOOT** from the HTC boot menu and connect the phone to the Mac by USB. Check that the phone displays **FASTBOOT USB**.
4. Run `fastboot devices` first. If it lists multiple devices, disconnect the others before checking the product and model.

```bash
fastboot devices
fastboot getvar product
fastboot getvar modelid
```

Only the Android M8 with `product` set to `m8_ul` and `modelid` set to `0P6B11000` passes the checks in this version. If the product is `LK2ND_MSM8974`, the phone is already in the second-stage loader. Return to the original HTC **FASTBOOT USB** screen.

## 2. Check the UEFI handoff

```bash
cd ~/Downloads/HTC-M8-UEFI-V3.8.0-dev &&
shasum -a 256 -c SHA256SUMS.txt &&
bash m8.sh probe
```

The launcher verifies both firmware files and all five scripts, checks the phone model, and starts the loader in RAM. The USB device disconnects and reconnects once. After the script recognizes the second stage, it checks memory, the display, the card, and the BCD store. It then sends the matching FD and passes the Mac’s current UTC time to initialize the clock.

When `M8 V3.8 RT PROBE` appears, the firmware is running its built-in control app. It checks the memory map, exits boot services, reads the clock, calls `SetVirtualAddressMap` with matching virtual and physical addresses, reads the clock again, and queries a missing variable. This run does not launch Windows.

- At `PROBE PASS`, photograph the screen and restart manually in HTC **FASTBOOT USB**. Run the Windows test below in the same directory.
- At `PROBE STOP` or an `ENTER` line that stays on screen, photograph the full display and check the [troubleshooting guide](DEMO.md). Keep the card unchanged.

```bash
bash m8.sh efi
```

The `efi` mode loads `\Windows\Boot\EFI\BOOTMGFW.EFI` from the ESP. UEFI uses `LoadImage` and `StartImage` with the actual device and file paths. If the file is missing or fails validation, startup stops. The loader never switches to the other EFI application automatically.

When the terminal says USB will disconnect, use the [on-screen guide](DEMO.md) to follow the handoff. Leave the cable in place and do not run `fastboot stage` again.

### V3.8 runtime signals after exit

V3.7 showed 1 for all four headers, 41,457 MainOS sector reads, zero SD errors and EBS OK on the phone. Keep the card, enter FASTBOOT USB, release both volume keys and run `bash m8.sh handoff`. It requests a runtime framebuffer mapping to trace the address transition. For a control run, use `bash m8.sh winload` on a separate boot. Header reads alone cannot prove kernel execution.

Photograph the entire screen with all four rows. RT FB MAP 1 means the final memory map covers the full framebuffer as runtime MMIO. Zero means no matching descriptor. FFFFFFFF means no matching map key. An EFI error reports a failed registration. Boot continues if registration fails.

| handoff markers | Left | Center | Right |
|---|---|---|---|
| First | Blue on SetVirtualAddressMap entry | Yellow on acceptance | Green just before success |
| Second | White on exit notification | Yellow on physical time call | Magenta on physical variable call |
| Third | Red on physical reset request | Cyan on virtual address notification | Green on framebuffer pointer conversion, red on failure |
| Fourth | Green on virtual time call | Magenta on virtual variable call | Red on virtual reset request |

Gray means no visible signal. An inaccessible or repainted display can hide progress. Even a converted pointer cannot confirm Windows startup.

Keep M8-V2-SD.img or the original EFIESP.img.partial in ~/Downloads/M8-Lumia-v2. This mode requires Python 3 and a matching local BCD. Save the terminal error if validation fails. The script checks the manager, sequence, default, paths and device fields. It sends the position of the one-time identifier and available header sector numbers to the phone. After verifying the original CRC, identifier and 48 sectors, the firmware changes that identifier in RAM to the default loader ID. BOOTARM remains the entry point. No key or first-boot marker is simulated.

| Display | Interpretation |
|---|---|
| BCD VIEW VERIFIED 00000030 | All 48 sectors matched through both partition and whole-disk views. |
| RAM BCD SECTORS | Block reads of RAM BCD sectors after verification, including repeat reads. |
| P2 FIRST REL and P2 LAST REL | Sector offsets relative to MainOS. FFFFFFFF means no read yet. The last value updates for the first 64 reads and every 64 reads thereafter and again at exit. |
| MFT START HITS | Reads of the first sector of the NTFS master file table. This alone cannot confirm kernel entry. |
| WINLOAD HEADER / KERNEL HEADER | First sectors of winload.efi and ntoskrnl.exe. |
| SYSTEM HEADER / HAL HEADER | First sectors of the SYSTEM hive and hal.dll. |

Keep M8-V2-SD.img or MainOS.img in ~/Downloads/M8-Lumia-v2. The script checks the MainOS SHA-256 before resolving files in the NTFS master file table. Boot can proceed without this optional map if BCD validation succeeds. A 1 means the expected sector was read with MZ or regf, 0 means no observed read, 2 means a signature mismatch and FFFFFFFF means no reliable location. Prefetch may also produce a hit. Run `python3 os370.py 15E55A` offline with the displayed P2 LAST REL in place of the example to look up possible files.

Capture the entire screen on a BCD RAM PLAN error, BCD VIEW FAILED, reset request or EBS OK. For a separate comparison of the Up key alone, use `bash m8.sh lumia-auto` on a later boot. This keeps the original BCD and the FAT marker simulation.

#### FAT marker and variable comparison

Only the exact full marker path accepts RAM writes after confirming absence on disk and reading back the synthetic entry. Capacity is limited to 4096 bytes and available clusters. Reset discards the contents. RAM MARK OPEN indicates a handle. RAM MARK BYTES gives the size after a write. Record the status beside RAM GROW FAIL if present. On a pre-exit reset, up to six prior variable names and vendor GUID prefixes replace part of the protocol display. The latest query follows VAR GET MISSES.

VAR GET OK counts successful reads, VAR GET MISSES counts missing variables and VAR SIZE PROBES counts short buffers. The list includes all three outcomes. The last name alone cannot explain the reset. SetupMode=1 and SecureBoot=0 describe this RAM firmware only. Hardware security settings stay unchanged. No DeviceID is generated.

The script uses Python 3 to read M8-V2-SD.img in ~/Downloads/M8-Lumia-v2 or EFIESP.img.partial if the image is absent. An asterisk marks the BCD default. Actual boot selection remains unknown. Only lumia-view continues after a missing image or BCD checksum mismatch. Run `bash m8.sh bcd` for the offline report alone.

SPILL ABS LBA identifies the next sector. RAM FAT CLUSTER indicates a virtual extension. FAT STEP 8 searches the first 1024 FAT sectors and checks corresponding entries in each copy. Photograph any failure and keep the card intact. FAT RAW READS counts sector hits outside the internal lookup. FAT FS READS counts internal hits. If setup fails, photograph FAT STEP, FAT REL LBA and SD ERROR.

### V3.0 reset comparison

If you reproduced the reset on V2.9, run `bash m8.sh lumia` first. BOOTARM now supports the RAM marker described below. If RESET BEFORE EXIT appears, photograph the entire screen, return manually to FASTBOOT USB and run `bash m8.sh lumia-up`. On the first read only, the firmware supplies one Up key if no key is held or pending. This may change a menu selection. Leave volume keys untouched in both runs.

* RESET CALLER VA is the return address of the reset call. RESET DATA BYTES is the length supplied. Restart manually after the diagnostic halt.
* Read GUID A through D in order under LAST LOCATE, HANDLE or OPEN FAIL. A successful query does not clear the last failure.
* On a pre-exit reset, VAR GET MISSES and VAR SET UNSUPPORTED each precede the last variable name (up to 24 characters) and vendor GUID prefix. An optional lookup can fail without causing the reset.

### First boot marker experiment

Start with `bash m8.sh efi`. Only a missing `\Windows\System32\boot\FirstBootPostFlash.Done` on the ESP can be created in RAM, up to 4096 bytes. Raw sector reads still see the underlying card. An existing file stays untouched.

If `RAM MARK CREATED 00000000` is followed by a reset request, restart manually into HTC FASTBOOT USB and run `bash m8.sh resume` from the same directory. This simulates an empty file and shows `RAM MARK SIMULATED` on first lookup. If `RAM MARK BYTES` is nonzero or the marker row has been overwritten, photograph the result first. This mode does not restore contents, persist progress or reset hardware.

## 3. Compare modes on the same card

Run one mode per boot. Return to the original **FASTBOOT USB** screen between attempts. Use the same card, test package, and power source.

| What to compare | Run in the extracted directory |
|---|---|
| Original BOOTARM path | `bash m8.sh lumia` |
| BOOTARM with BLT-only graphics | `bash m8.sh lumia-blt` |

The legacy `ms` mode looks for `\EFI\Microsoft\Boot\bootmgfw.efi`. The RM-1045 ESP used here has no file at that location. Leave the directory structure intact. There is no need to rename or copy an EFI file.

## Prepare a test card

Only follow this section when creating a new card. The project uses specific images from a Lumia RM-1045 on the same SoC platform. You supply the operating system. The preparation tool takes two extracted partition images and cannot open FFU or HTC NBH files directly.

Place both images in `~/Downloads/M8-Lumia-v2/` with the exact filenames below. Make sure you have at least 3 GB of additional free space and that `M8-V2-SD.img` does not already exist in that directory.

| File | Bytes | Expected SHA-256 |
|---|---:|---|
| `EFIESP.img.partial` | 33,554,432 | `7cd8a47c425d53d5ca455096844e9ef40e4b16868f7e9caf1c5ef07b3fa31904` |
| `MainOS.img` | 2,753,560,576 | `cf87529ecf9f9db106a5da9fc0a37ac645f00b2486e54a33bbc1455abde00de7` |

```bash
cd ~/Downloads/HTC-M8-UEFI-V3.8.0-dev &&
shasum -a 256 -c SHA256SUMS.txt &&
bash m8.sh prepare
```

The tool converts the ESP to FAT32, copies MainOS, and reads it back for verification. It creates **`M8-V2-SD.img` (2,887,778,304 bytes)** alongside the input files. This step only creates a local file.

> [!WARNING]
> Writing the image to a physical card **overwrites the card’s partition table and data**. Use a dedicated blank microSD card. Never select an internal drive or reuse a disk number from someone else’s instructions.

1. Run `diskutil list external physical` before and after inserting the card. Check which device appeared, its capacity, and the card reader name.
2. Use an imaging tool that can write a raw image to a whole disk and verify it by reading it back. Select `M8-V2-SD.img` and double-check the target card before writing.
3. After verification, eject the card safely. If macOS asks to initialize an unrecognized partition, choose **Ignore**.

Keep the physical MBR layout unchanged. The first partition uses FAT32 and starts at LBA 184320. The second uses NTFS and starts at LBA 262144. Do not resize them or convert the partition table. UEFI builds the GPT view expected by the BCD in memory.
