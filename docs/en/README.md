[繁體中文](../../README.md) · **English**

![HTC One M8 showing the UEFI handoff status and memory readings](../assets/m8.svg)

# HTC One M8 UEFI

This project loads Windows Phone 8.1 Boot Manager from a microSD card on the Android edition of the HTC One M8. It keeps the original boot menu intact, loads ARM32 UEFI into RAM over USB, and shows how far the phone gets during startup.

**[Get the test build](https://github.com/AsungLee/HTC-M8-UEFi/actions/workflows/m8-uefi-v100.yml) · [Setup and boot](INSTALL.md) · [Boot demo and troubleshooting](DEMO.md) · [Changelog](CHANGELOG.md) · [Build archive](BUILDS.md)**

> [!IMPORTANT]
> **The M8 has read MainOS sectors and displayed `EBS RETURN OK` on real hardware.** This confirms that UEFI exited boot services successfully. We have yet to confirm that the Windows kernel starts or that the lock screen appears. The banner illustrates readings from the phone.

## What V2.6.0-dev tests

The RM-1045 test card contains two different EFI applications. Compare `efi` and `lumia` to see which one gets further while keeping the same card, boot menu, and display mode. Use `lumia-blt` separately to test the display path.

| Command | File on the EFI system partition (ESP) | On-screen label |
|---|---|---|
| `bash m8.sh efi` | `\Windows\Boot\EFI\BOOTMGFW.EFI` | `V2.6 WIN EFI` |
| `bash m8.sh lumia` | `\EFI\BOOT\BOOTARM.EFI` | `V2.6 BOOTARM` |
| `bash m8.sh lumia-blt` | `\EFI\BOOT\BOOTARM.EFI` with BLT-only graphics | `V2.6 BOOTARM` |

V2.6 built successfully and passed host tests for EFI reads and error handling. **V2.5 and V2.6 still need testing on the phone.** Both EFI applications use the Boot Configuration Data (BCD) store to decide what to load next.

## Quick start with a prepared card

Use an Android M8 with product ID `m8_ul`, model ID `0P6B11000`, and support for `fastboot boot`. If you need to prepare a card, start with the [setup guide](INSTALL.md).

Insert the verified RM-1045 card, enter HTC **FASTBOOT USB**, and connect only the test phone to your Mac. Extract the V2.6 Actions artifact into Downloads, then run these commands once.

```bash
cd ~/Downloads/HTC-M8-UEFI-V2.6.0-dev &&
bash m8.sh efi
```

The script checks four files, then verifies the device and the card. When USB disconnects, watch the phone. Take a photo of the entire screen, including both rows of small color markers at the top and the last line at the bottom.

## What we have seen on the phone

| Stage | Result |
|---|---|
| Input and display | The volume keys work. The 1080 × 1920 panel displays RGB565 color bars and text. |
| ARM32 firmware | The platform starts from RAM, reaches the DXE phase, and exposes the Graphics Output Protocol (GOP). |
| Storage | With Lumia RM-1045 test data, the loader reads the BCD from FAT32 and accesses MainOS sectors on the second partition. |
| Handoff | V2.1 hit a Data Abort during `ExitBootServices`. V2.2 was the first version observed to return successfully. |
| Next check | Compare both EFI paths after handoff. Look for new runtime service calls or a Windows screen. |

## Limits and safety

The launcher never issues `flash` or `erase`. UEFI provides read-only disk access and presents a virtual GPT while boot services are active. The physical card keeps its MBR. After handoff, the operating system needs its own drivers for the storage controller, display, and other hardware. Full hardware support, persistent UEFI variables, and a complete Windows boot remain unverified.

This project does not distribute Windows or vendor ROMs. Back up your data and use trusted files. CRC checks detect mismatches. This boot path does not verify EFI digital signatures.

## Development and credits

The [M8 build workflow](../../.github/workflows/m8-uefi-v100.yml) contains the platform changes, UEFI modules, launcher, and packaging steps. The [backup workflow](../../.github/workflows/m8-source-backup.yml) creates a Git archive and tests a clean restore.

Maintained by [AsungLee](https://github.com/AsungLee). The boot layer adapts [lk2nd 0.16.0](https://github.com/msm8916-mainline/lk2nd/tree/0.16.0) and draws on its hardware initialization and boot design. Thanks to the contributors to Little Kernel, Qualcomm, lk2nd, and [TianoCore EDK II](https://github.com/tianocore/edk2/tree/edk2-stable202002). The [base license](../../LICENSE), [lk2nd license](../../lk2nd/LICENSE), and copyright notices in the source files remain in place.
