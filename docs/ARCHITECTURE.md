# How bilinux is assembled

bilinux combines Debian 13 with two shared package lists and one small architecture-independent Debian package. Debian supplies the kernel, installer, repositories and OS identification. bilinux controls the package selection, boot menu, login banner and verification scripts.

```mermaid
flowchart TD
    C[Core list] --> P[Profile selection]
    R[Research additions] --> P
    C --> D[bilinux-base.deb]
    R --> D
    P --> S[Installer preseed]
    S --> I[Extended initrd]
    D --> I
    N[Debian netboot inputs] --> I
    N --> K[Installer kernel]
    I --> A[amd64 GRUB rescue image]
    K --> A
    I --> B[arm64 EFI boot image and ISO]
    K --> B
    A --> T[Interactive Debian Installer]
    B --> T
    M[Debian package mirror] --> T
    T --> W[Installed workstation]
    D --> V[Cloud-init seed]
    G[Debian generic cloud image] --> H[Headless base VM]
    V --> H
```

## Build boundaries

1. [Package assembly](../scripts/package) stages the [package tree](../package) and copies both lists into `/usr/share/bilinux`. The resulting package contains metadata and configuration. Installing it alone does not request the packages in the lists.
2. [ISO assembly](../scripts/iso) checks the downloaded netboot kernel, initrd and ARM GRUB package against pinned SHA-256 values. It builds Core and Research for each target. Research appends [its list](../profiles/research.list) to [Core](../profiles/core.list).
3. The builder appends a compressed cpio archive containing the preseed and base package to each installer initrd. The early command writes a profile marker to the serial console. The installer obtains the requested packages through `pkgsel/include`. The late command installs the local base package inside the target system.
4. The amd64 path uses `grub-mkrescue`. The arm64 path creates a standalone GRUB EFI executable, places it on a FAT filesystem and embeds that as an EFI boot image. Output hashes cover both editions for both architectures and the base package.

## What each test establishes

| Evidence | Scope |
| --- | --- |
| File checksums and package inspection | Build outputs and selected content |
| Serial marker from [amd64](../scripts/smoke) or [arm64](../scripts/smoke-arm) | Firmware, kernel, initrd and early preseed execution |
| [Cloud guest](../scripts/vm) with [experiment](../scripts/experiment) | Base package installation and one numerical result through SSH |
| [Fresh disk installation](INSTALL.md) | Mirror resolution, target package state, bootloader and interactive sessions |
| Workload tests | Specific compilers, libraries and devices under recorded conditions |

The cloud route starts from a Debian generic image. The first launch creates a key pair, seed image and writable virtual disk. Later launches reuse that disk, so changing a profile or rebuilding the package alone cannot refresh an existing guest. Use a separate checkout for a clean experiment.

## Reproducibility and privacy

Boot input hashes constrain what enters the image. Host GRUB versions, creation times and mirror contents may vary. Record the source revision, build tool versions, ISO digest, installed package versions, dataset digest and hardware with each experiment. Repeat measurements after a kernel or driver change.

Keep the entire `out/` directory local. It can contain machine keys, logs, caches and writable disks alongside distributable artifacts. Prepare releases from an explicit list of reviewed files. See [contribution guidance](../CONTRIBUTING.md) for evidence to include in reviews.

## First login and upgrades

The Debian installer creates its first user before the package is installed. The final installation command therefore runs `bilinux-desktop` under that user's identity. New accounts receive the same files through `/etc/skel`. Existing users can run the helper explicitly to fill gaps without replacing existing paths. It handles the four files listed in [the keyboard guide](KEYS.md). Review custom XDG paths before running it.

LightDM reads the vendor configuration in `/usr/share/lightdm`. Put local greeter overrides under `/etc/lightdm`. The package selects i3 for new sessions. Window Maker and Enlightenment retain their native configuration and first-run behavior. The bar in i3 and Sway reads `/usr/share/bilinux/status.conf`.
