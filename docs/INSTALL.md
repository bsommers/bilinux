# Install bilinux in a virtual machine

This prototype targets disposable VMs. The images start Debian Installer and fetch packages from a mirror. Keep a network connection available through the first reboot. The current test suite checks early installer startup. Treat a completed installation and a usable desktop as separate milestones.

## Choose media

| Guest CPU | Firmware | Desktop | Desktop plus research tools |
| --- | --- | --- | --- |
| Intel or AMD x86_64 | BIOS or plain UEFI | `bilinux-core-amd64.iso` | `bilinux-research-amd64.iso` |
| AArch64 | Plain UEFI | `bilinux-core-arm64.iso` | `bilinux-research-arm64.iso` |

Core requests Enlightenment, Window Maker, i3 and Sway. Research includes Core and adds compilers, scientific Python, R, container tools and infrastructure clients. Review [package coverage](../PACKAGES.md) for optional components. AArch64 refers to a generic virtual machine. Booting a particular physical board or installing directly on Apple hardware needs separate qualification.

## Build from a checkout

Use a graphical amd64 Linux workstation with a Debian-family package manager. These commands install build and test dependencies on the host. Run the actual build as an ordinary user from the checkout root.

```bash
sudo apt-get update
sudo apt-get install bash curl ca-certificates coreutils findutils dpkg cpio gzip \
  grub-common grub-pc-bin grub-efi-amd64-bin mtools xorriso \
  qemu-utils qemu-system-x86 qemu-system-gui ovmf
scripts/iso
(cd out && sha256sum -c SHA256SUMS)
```

Expect four ISO images and one `bilinux-base.deb` to pass. The manifest checks local file integrity. It does not authenticate the publisher. The installer uses a moving Debian mirror, so save the installed versions for each run.

## Create the guest

Start with 4 GiB of RAM, two virtual CPUs and a fresh 64 GiB sparse virtual disk. Allocate more for large experiments. Use an emulated network interface with NAT and DHCP. Keep host drives and shared folders detached.

- **x86_64** — Set `ISO=$PWD/out/bilinux-core-amd64.iso` in Bash, then follow [the blank-disk QEMU example](../VM.md#2-install-on-a-blank-qemu-disk). Change the filename for Research. If UEFI stalls, record the firmware build and try BIOS on a fresh disk.
- **AArch64** — Copy the chosen ISO to the virtualization host. In a graphical VM manager such as UTM on Apple Silicon, create an ARM64 Linux VM with UEFI, a writable disk, a virtual display, a keyboard and a network adapter. Attach the ISO as removable optical media and boot it first. This interactive setup still needs verification.

Use plain firmware in the test VM. Secure Boot and bare-metal upgrades are outside the tested scope.

## Install

1. Check the GRUB entry for the expected profile. Select the language, region and keyboard layout.
2. Configure networking. Select a reachable Debian mirror if prompted. Supply proxy details only when your network requires them.
3. Choose a guest hostname and create a regular account. To give the first user Debian's usual sudo setup, leave the root password empty when offered that option and choose a strong user password.
4. Confirm that the only disk is the blank virtual disk you created. Guided partitioning with a single filesystem is suitable for this trial. Check the target and size before confirming writes. Cancel if a host disk appears.
5. Keep standard system utilities selected. Leave extra desktop tasks unchecked. The profile requests its own session packages. Choose LightDM if asked to select a display manager.
6. Install the bootloader on the virtual disk. At completion, disconnect the ISO and boot the disk. If the VM exits with `-no-reboot`, restart it without the ISO.

## Check the installed guest

Open a terminal in the guest. Debian 13 should remain the OS identity. The base package carries both lists even on Core. Choose the actual installed edition below. A successful check prints no missing packages and exits with status zero.

```bash
(
  set -eu
  edition=core  # change to research for that image
  cat /etc/os-release
  dpkg-query -W bilinux-base
  cd /usr/share/bilinux
  set -- core.list
  if [ "$edition" = research ]; then set -- "$@" research.list; fi
  failed=0
  while read -r pkg; do
    if ! dpkg-query -W -f='${Status}\n' "$pkg" 2>/dev/null | grep -qx 'install ok installed'; then
      echo "Missing $pkg"
      failed=1
    fi
  done < <(cat "$@")
  exit "$failed"
)
```

Save a package inventory in the guest and check for unfinished package configuration.

```bash
dpkg-query -W > "$HOME/bilinux-packages.tsv"
sudo dpkg --audit
df -h /
```

Try i3 first. Select each available session from the greeter, open a terminal and log out. If the greeter omits Sway, try `sway` from a fresh local text console as the regular user. Record any graphics errors. Reboot again and verify that the disk starts without the ISO.

Snapshot the powered-off VM before major changes. For an update test, run `sudo apt-get update` and `sudo apt-get upgrade` in the guest, review the changes and repeat the boot and session checks. The local bilinux package requires a separate rebuild for profile changes.

## Troubleshooting

| Symptom | First check | Next step |
| --- | --- | --- |
| Cached input fails SHA-256 | Check the filename in the build log | Move that one file out of `out/cache` and retry. Investigate recurring mismatches before changing pins. |
| No bootable media | Compare ISO architecture, firmware and optical drive order | Check the ISO hash. Start with a clean firmware variables file. |
| Installer stops at mirror selection | Inspect DHCP, DNS, guest clock and proxy | Check the installer log at `/var/log/syslog`. A working host browser alone cannot demonstrate guest connectivity. |
| Missing tools after reboot | Compare installed packages against the selected lists | Check `/var/log/installer/syslog` for pkgsel or late command failures before installing anything manually. |
| Greeter returns immediately | Inspect `journalctl -b -u lightdm` and `ls /usr/share/{x,wayland-}sessions` | Try an X11 session and record the display adapter and guest driver. |
| Cloud guest has no desktop | Check whether you ran `scripts/vm` | Use the ISO and a blank disk for a desktop installation. The cloud guest exercises the base package only. |

Include sanitized diagnostics in a [test report](../CONTRIBUTING.md). Keep guest keys, disk images, tokens and raw installer logs private.
