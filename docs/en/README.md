[繁體中文](../../README.md) · **English**

![HTC One M8 showing the UEFI handoff status and memory readings](../assets/m8.svg)

# HTC One M8 UEFI

This project loads Windows Phone 8.1 Boot Manager from a microSD card on the Android edition of the HTC One M8. It keeps the original boot menu intact, loads ARM32 UEFI into RAM over USB, and shows how far the phone gets during startup.

**[Get the test build](https://github.com/AsungLee/HTC-M8-UEFi/actions/workflows/m8-uefi-v100.yml) · [Setup and boot](INSTALL.md) · [Boot demo and troubleshooting](DEMO.md) · [Changelog](CHANGELOG.md) · [Build archive](BUILDS.md)**

> [!IMPORTANT]
> **The M8 has read MainOS sectors and displayed `EBS RETURN OK` on real hardware.** This confirms that UEFI exited boot services successfully. We have yet to confirm that the Windows kernel starts or that the lock screen appears. The banner illustrates readings from the phone.

## What V3.8.0-dev tests

V3.7 showed 1 for all four headers, 41,457 MainOS sector reads, zero SD errors and EBS OK on the phone. Keep the card, enter FASTBOOT USB, release both volume keys and run `bash m8.sh handoff`. It requests a runtime framebuffer mapping to trace the address transition. For a control run, use `bash m8.sh winload` on a separate boot. Header reads alone cannot prove kernel execution.

| Command | Application source | On-screen label |
|---|---|---|
| `bash m8.sh handoff` | Same OS selection as winload with runtime mapping diagnostics | `V3.8 HANDOFF` |
| `bash m8.sh winload` | BOOTARM using the existing OS entry in a RAM copy of the BCD | `V3.8 WIN PLAN` |
| `bash m8.sh lumia-auto` | FAT marker control without simulated keys | `V3.8 FAT AUTO` |
| `bash m8.sh probe` | M8Probe inside the firmware | `M8 V3.8 RT PROBE` |
| `bash m8.sh efi` | `\Windows\Boot\EFI\BOOTMGFW.EFI` | `V3.8 WIN EFI` |
| `bash m8.sh resume` | Same EFI with simulated empty RAM marker | `V3.8 WIN EFI` |
| `bash m8.sh lumia` | `\EFI\BOOT\BOOTARM.EFI` | `V3.8 BOOTARM` |
| `bash m8.sh lumia-up` | Same path with one Up key on an idle first read | `V3.8 UP TEST` |
| `bash m8.sh lumia-next` | File interface only | `V3.8 UP RESUME` |
| `bash m8.sh lumia-view` | FAT directory overlay | `V3.8 FAT VIEW` |
| `bash m8.sh lumia-blt` | `\EFI\BOOT\BOOTARM.EFI` with BLT-only graphics | `V3.8 BOOTARM` |

**On a new setup, run `probe` first.** It ends at `PROBE PASS` or `PROBE STOP`. After a pass, restart manually in HTC FASTBOOT USB and choose `lumia`. V3.8 awaits hardware testing.

## Quick start with a prepared card

Use an Android M8 with product ID `m8_ul`, model ID `0P6B11000`, and support for `fastboot boot`. If you need to prepare a card, start with the [setup guide](INSTALL.md).

Insert the verified RM-1045 card, enter HTC **FASTBOOT USB**, and connect only the test phone to your Mac. Extract the V3.8 Actions artifact into Downloads, then run these commands once.

```bash
cd ~/Downloads/HTC-M8-UEFI-V3.8.0-dev &&
bash m8.sh probe
```

The script checks seven files, then verifies the device and the card. When USB disconnects, watch the phone. Photograph the full screen, including all top markers and the test result.

## What we have seen on the phone

| Stage | Result |
|---|---|
| Input and display | The volume keys work. The 1080 × 1920 panel displays RGB565 color bars and text. |
| ARM32 firmware | The platform starts from RAM, reaches the DXE phase, and exposes the Graphics Output Protocol (GOP). |
| Storage | With Lumia RM-1045 test data, the loader reads the BCD from FAT32 and accesses MainOS sectors on the second partition. |
| Handoff | V2.1 hit a Data Abort during `ExitBootServices`. V2.2 was the first version observed to return successfully. |
| Next check | Check all four header results and the runtime markers after exit. |

## Limits and safety

The launcher never issues `flash` or `erase`. UEFI provides read-only disk access and presents a virtual GPT while boot services are active. The physical card keeps its MBR. After handoff, the operating system needs its own drivers for the storage controller, display, and other hardware. Full hardware support, persistent UEFI variables, and a complete Windows boot remain unverified.

This project does not distribute Windows or vendor ROMs. Back up your data and use trusted files. CRC checks detect mismatches. This boot path does not verify EFI digital signatures.

## Development and credits

The [M8 build workflow](../../.github/workflows/m8-uefi-v100.yml) contains the platform changes, UEFI modules, launcher, and packaging steps. The [backup workflow](../../.github/workflows/m8-source-backup.yml) creates a Git archive and tests a clean restore.

Run the [M8Probe host test](../../tests/test_m8_probe.py) from the repository root on x86-64 Linux with GCC and Python 3. Pass the extracted directory containing `M8Pkg`. Mock UEFI services exercise key retries, malformed descriptors, CRC errors and failed calls.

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

Maintained by [AsungLee](https://github.com/AsungLee). The boot layer adapts [lk2nd 0.16.0](https://github.com/msm8916-mainline/lk2nd/tree/0.16.0) and draws on its hardware initialization and boot design. Thanks to the contributors to Little Kernel, Qualcomm, lk2nd, and [TianoCore EDK II](https://github.com/tianocore/edk2/tree/edk2-stable202002). The [base license](../../LICENSE), [lk2nd license](../../lk2nd/LICENSE), and copyright notices in the source files remain in place.
