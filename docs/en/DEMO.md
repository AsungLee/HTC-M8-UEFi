[繁體中文](../DEMO.md) · **English**　/　[Project home](README.md) · [Setup and boot](INSTALL.md) · [Changelog](CHANGELOG.md)

# Boot demo and troubleshooting

![Illustration of the M8 display at the UEFI handoff](../assets/m8.svg)

The illustration combines readings observed on the M8. The guide below distinguishes expected V3.8 output from earlier tests on the phone.

## Start with the independent test

After the card passes preflight, `bash m8.sh probe` starts M8Probe from the firmware. It calls DXE directly without Windows or the Windows tracing layer. It intentionally stops on the results page. Values on the right are hexadecimal.

| Last display | Interpretation |
|---|---|
| Failure at `PROBE SECTION` or `PROBE LOAD` | The embedded app did not start. Record the status. |
| `PROBE STOP 02 / 03 / 05` | Check the memory map, runtime pointer coverage or exit status, respectively. A stale map key permits up to three attempts in total. |
| `PROBE STOP 06 / 0B` | Check `TABLE ERROR MASK` before or after conversion. Bit 0 means BootServices is still present. Bits 1 and 2 flag system and runtime table CRC errors. |
| `PROBE STOP 07 / 0C` | The clock failed or returned an out-of-range value before or after conversion. |
| `PROBE STOP 08 / 0A` | The ARM32 runtime map could not be built or `SetVirtualAddressMap` returned an error. |
| `PROBE STOP 0E` | The variable query did not return the expected `EFI_NOT_FOUND`. The query status `8000000E` by itself is expected. |
| `PROBE PASS` | The identity mapping and service checks finished. Windows can use a different mapping. The kernel and hardware drivers still require device testing. |

If the last line says `ENTER`, capture it and the preceding values. The last display update alone cannot identify where execution stopped. Restart manually.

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

WIN EFI created the RAM marker and the last open succeeded. The loader requested a pre-exit cold reset with return address 15506C3A and no payload. The last variable miss was DeviceID. GPT P2 IO was zero. These observations do not establish the reset cause.

If you reproduced the reset on V2.9, run `bash m8.sh lumia` first. BOOTARM now supports the RAM marker described below. If RESET BEFORE EXIT appears, photograph the entire screen, return manually to FASTBOOT USB and run `bash m8.sh lumia-up`. On the first read only, the firmware supplies one Up key if no key is held or pending. This may change a menu selection. Leave volume keys untouched in both runs.

* RESET CALLER VA is the return address of the reset call. RESET DATA BYTES is the length supplied. Restart manually after the diagnostic halt.
* Read GUID A through D in order under LAST LOCATE, HANDLE or OPEN FAIL. A successful query does not clear the last failure.
* On a pre-exit reset, VAR GET MISSES and VAR SET UNSUPPORTED each precede the last variable name (up to 24 characters) and vendor GUID prefix. An optional lookup can fail without causing the reset.

### First boot marker experiment

Start with `bash m8.sh efi`. Only a missing `\Windows\System32\boot\FirstBootPostFlash.Done` on the ESP can be created in RAM, up to 4096 bytes. Raw sector reads still see the underlying card. An existing file stays untouched.

If `RAM MARK CREATED 00000000` is followed by a reset request, restart manually into HTC FASTBOOT USB and run `bash m8.sh resume` from the same directory. This simulates an empty file and shows `RAM MARK SIMULATED` on first lookup. If `RAM MARK BYTES` is nonzero or the marker row has been overwritten, photograph the result first. This mode does not restore contents, persist progress or reset hardware.

## Follow a boot in three stages

```mermaid
flowchart TD
    A["HTC FASTBOOT USB · Original menu"] --> B["Load firmware over USB and check the card and BCD"]
    B --> C["efi · BOOTMGFW.EFI under Windows"]
    B --> D["lumia · BOOTARM.EFI under EFI"]
    C --> E["UEFI LoadImage and StartImage"]
    D --> E
    E --> F["Read MainOS sectors"]
    F --> G["ExitBootServices"]
    G -.-> H["Windows kernel and display · Unverified"]
```

### 1. Watch the Mac terminal

This excerpt shows what the V3.0 code should print in `efi` mode, with repeated lines omitted. The first `m8-sd` check looks in the standard directory, so `BOOTMGFW bytes` may be zero. After the script sends the FD, check that the second pass selects the file under `Windows`.

```text
RM1045 layout OK
Windows Boot EFI selected
BOOTMGFW CRC32: 0x4b1bc8d7
EFI files differ
Starting Windows/Boot/EFI/BOOTMGFW.EFI
FD CRC32: PASS; RAM copy complete
Leaving LK2nd. USB will disconnect.
```

At this point the loader has selected a file and is ready to transfer control. Watch the phone for the next result.

### 2. Read the white text on the phone

| Field | What it tells you |
|---|---|
| `V3.8 WIN EFI` | UEFI loaded the new image, checked its device path, and is ready to start it. |
| `V3.8 BOOTARM` | The loader selected the original path. BLT-only mode uses the same label. |
| `SD ERROR` | Zero means the loader has recorded no card read errors so far. For a nonzero value, photograph the error code and `LAST ABS LBA`. |
| `BCD FILE READS` and `BCD SECTORS` | The boot application can read sectors directly. The file counter can stay at zero even after reads from the BCD sectors. |
| `MAINOS SECTORS` | This counts sectors read from the second partition, including repeated reads. A nonzero value confirms access to MainOS. Kernel execution still needs separate evidence. |
| `RW LOOKUP` or `CREATE LOOKUP` | Latest lookup on a write or create request. Zero means found and 8000000E means missing. A new memory map can overwrite this row. Writes remain blocked. |
| `RESET BEFORE EXIT` or `RESET AFTER EXIT` | A reset request arrived before or after the exit event. The value is the type. The next row is the caller-supplied status, which may be zero. Photograph the screen and restart manually. |
| `V3.8 EBS OK` | Previously `EBS RETURN OK`. Boot services exited. Firmware diagnostics may stop updating here. |
| `RT BAD MASK` | Zero means the 14 service entry points and four data pointers passed the runtime range check. `FFFFFFFF` means no matching map. Record any other values. |

### 3. Two marker rows in other modes

Look above the diagnostics for short blocks of color. The full-width background bars serve a different purpose. If two boots show the same counters, compare these markers.

| Row | Left | Center | Right |
|---|---|---|---|
| Top · Virtual address transition | Blue at entry to `SetVirtualAddressMap` | Yellow after initial checks | Green near the end of the transition |
| Bottom · Exit event and runtime services | White on the exit event | Yellow on a time query | Magenta on a variable service call |

The firmware attempts to draw the runtime service markers only after the exit event and before the virtual address change notification. It skips them if it cannot confirm the framebuffer mapping. Missing markers alone cannot tell you whether the CPU stopped.

## Read a result from an earlier hardware test

One M8 showed `MAINOS SECTORS 0000A1C0`, `SD ERROR 00000000`, and `EBS RETURN OK 00000000`. The counters are hexadecimal. At 512 bytes per sector, `0xA1C0` means 41,408 sectors, or about 20.2 MiB. This run got past the earlier card read and exit failures. What happened after the handoff remains unknown.

## Troubleshooting

| Message or symptom | What to check first |
|---|---|
| `Connect only one M8` or `Expected HTC m8_ul` | Connect a single phone in the original HTC FASTBOOT USB mode. Check `product` and `modelid`. Keep the model checks enabled. |
| `M8 RAM loader timeout` | Check the data cable and whether the USB device reappeared. Return to the original FASTBOOT USB screen before retrying. |
| `hd2 absent` followed by `SDCC2 card init OK` | The fallback card initialization worked. Continue watching the boot. If initialization fails, power off the phone and reseat the card before retrying. |
| `FD format or CRC mismatch` | Extract one complete package into a fresh directory. Restart the phone and run the full script again. Changing directories leaves the previously staged FD in RAM. |
| `RM1045 SD layout or BCD mismatch` | Compare partition start LBAs, partition sizes, and the BCD version against the expected layout. Leave the original card unchanged. |
| `Windows Boot EFI directory missing`, wrong file size, or CRC mismatch | The new path cannot use that file. Verify the source, then try the original path with `lumia` for comparison. |
| `0xc0000225` | Windows Boot Manager reported a BCD problem in an earlier test. Check the complete store and the disk and partition identifiers. A `regf` header alone cannot establish that the store is valid. |
| Red band with `DATA ABORT` | Record `FAULT PC`, `DFSR`, `DFAR`, and the last service. V2.1 hit this during exit. V2.2 corrected the affected path. |
| Screen stays at `V3.8 EBS OK` | Capture `RT BAD MASK` and all marker rows. Compare with the `probe` result. Both V2.6 paths had the same last display. |
| Short red mark below the left edge of the two rows | Firmware may have received a reset request. Restart manually. Hardware reset is unavailable and the marker is suppressed after virtual transition. |

When reporting a result, include the version, command, final terminal output, and a full-screen photo. Redact serial numbers, IMEIs, and personal file paths before posting publicly.
