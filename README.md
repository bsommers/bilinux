![bilinux logo and project banner](docs/assets/logo.png)

# bilinux 0.3.1 · Bil's Linux

A Debian 13 workstation for coding, AI and scientific experiments, available as an experimental network installer for x86-64 and Arm64.

[Gallery](docs/GALLERY.md) · [Shortcuts](docs/KEYS.md) · [Install](docs/INSTALL.md) · [Architecture](docs/ARCHITECTURE.md) · [Testing](docs/TESTING.md) · [Contribute](CONTRIBUTING.md) · [Artwork](docs/BRAND.md)

## Getting started

[Handbook](docs/README.md) · [Purpose](docs/PURPOSE.md) · [First session](docs/GETTING_STARTED.md) · [User manual](docs/USER.md) · [System administration](docs/SYSTEM.md) · [Examples](docs/EXAMPLES.md)

Try `python3 scripts/experiment` from this checkout with Python 3.10 or newer. Expect predictions of **10.4** and **12.2**. To install a desktop, start with the [VM guide](docs/INSTALL.md). Choose Core for the desktop or Research for compilers, notebooks and scientific libraries.

## Research workstation

[0.3.0 release and upgrade notes](docs/RELEASE-0.3.0.md) · [JupyterLab](docs/NOTEBOOK.md) · [Handwritten digits](docs/DIGITS.md) · [Environment records](docs/LOCK.md) · [Julia and Goose](docs/TOOLS.md)

On an installed Research guest, start with a new directory and run

```bash
bilinux-lab init first-study
cd first-study
bilinux-lock capture environment.json --input regression/train.py --input digits.py
bilinux-lab check
bilinux-lock verify environment.json
```

The packaged checks run without a Git checkout or a model download. They train a CPU regression, render its notebook and classify handwritten digits.

## Workstation preview

[![bilinux 0.2.0 running i3 on arm64](docs/screenshots/i3.png)](docs/GALLERY.md)

| [Window Maker](docs/GALLERY.md#window-maker--interference-patterns) | [Enlightenment](docs/GALLERY.md#enlightenment--standard-profile) | [Sway](docs/GALLERY.md#sway--research-checks) |
| --- | --- | --- |
| [![Window Maker](docs/screenshots/wmaker.png)](docs/screenshots/wmaker.png) | [![Enlightenment](docs/screenshots/enlightenment.png)](docs/screenshots/enlightenment.png) | [![Sway](docs/screenshots/sway.png)](docs/screenshots/sway.png) |

The [gallery](docs/GALLERY.md) includes the login screen and the code behind the plot. See [virtual display tests](docs/GUI-TESTS.md) for the validation procedure.

## Why do we need yet another distro?

Imagine a student hands you a working notebook. On your machine the compiler is newer, the Python wheels differ, and the GPU driver rejects the runtime. Which difference changed the result? A lab can lose a week answering that question.

bilinux gives the lab a common starting point. One person can use Window Maker on an older workstation, another can tile terminals in i3 on a laptop, and both can report which base, tools and experiment environment they ran. The desktop is a personal choice. The environment behind a published result should be something a colleague can reconstruct.

Debian already maintains the kernel, package manager and most of the software we need. Our job is to choose a small set of combinations, test them together, document failures and make a clean machine cheap to replace. A package list alone cannot reproduce a result. The project must also record resolved versions, data hashes, random seeds and hardware.

**The test for keeping bilinux** is a second researcher starting from a blank disk. Compare a documented stock Debian setup with bilinux on identical hardware. Time the first passing notebook, count manual fixes, and repeat after an update. If the profiles alone work just as well, ship those and retire the custom media.

## Try the prototype

Build locally using the commands below. Generated artifacts stay outside Git.

Four amd64 (x86_64) and arm64 (AArch64) **network installers** use [Debian Installer preseeding](https://www.debian.org/releases/trixie/amd64/apbs04.en.html). They need a Debian mirror during installation. Use a disposable VM with a blank disk. Choose locale, accounts and partitioning interactively. Leave the standard task selected and avoid adding a second desktop environment. The images carry the installer, package selections and bilinux .deb. They do not contain offline desktops or a live session.

| Profile | amd64 BIOS or UEFI | arm64 UEFI VM |
| --- | --- | --- |
| [Core](profiles/core.list) with Enlightenment, Window Maker, i3 and Sway | `out/bilinux-core-amd64.iso` | `out/bilinux-core-arm64.iso` |
| Core plus [Research](profiles/research.list) with compilers, scientific Python, R and infrastructure clients | `out/bilinux-research-amd64.iso` | `out/bilinux-research-arm64.iso` |

`out/bilinux-base.deb` installs the greeter theme, desktop templates, login banner, profile files and research exercises on either architecture. It leaves Debian's OS identity and update sources intact. `out/SHA256SUMS` covers these five artifacts. Never publish the entire out directory. It also holds private VM access keys and writable disks.

## Build and check

On an amd64 Debian-family host use Bash, curl, dpkg, cpio, gzip, grub-common, grub-pc-bin, grub-efi-amd64-bin, mtools and xorriso. The build extracts arm64 GRUB modules without installing them. The pinned input hashes came from Debian's HTTPS indexes. Mirror package selections still move with Debian updates.

```bash
scripts/iso
scripts/check
scripts/smoke   # qemu-system-x86 and ovmf
```

For Apple Silicon, copy the two arm64 ISOs into a directory on the Mac and run scripts/smoke-arm there under Bash with Homebrew QEMU. Boot tests check the profile marker from inside the installer. They stop before disk installation.

For a separate, headless amd64 development VM, install qemu-system-x86, qemu-utils, cloud-image-utils and openssh-client. Run scripts/vm in one terminal. It creates a 40 GiB sparse disk and applies the base package on first boot. It reuses the disk on later starts. In another terminal after cloud-init finishes run

```bash
scripts/ssh 'cloud-init status; dpkg-query -W bilinux-base'
scripts/ssh 'python3 -' < scripts/experiment
scripts/ssh 'sudo poweroff'
```

The small linear regression should predict 10.4 and 12.2. This tests Python and SSH. See [test results](docs/TEST_RESULTS.md) for the scope of desktop and research testing.

## Delivery plan

[Dependency graph and exit criteria](docs/ROADMAP.md) · [Workstation](docs/WORKSTATION.md) · [Research](docs/RESEARCH.md)

1. **Base and boot** · Build both profiles for both architectures. Check hashes, firmware boot, installer profile loading, SSH and a numerical result on the separate base VMs.
2. **Install and recover** · Complete four fresh installs. Compare requested packages with dpkg output, save versions and disk usage, reboot, upgrade and recover from a bad update. Test every session with a new user and document Wayland graphics requirements. See [VM lab](VM.md).
3. **Research environments** · Run [the workload matrix](PACKAGES.md). Maintain the Julia and Goose pins and evaluate K9s. Test Docker and containerd on isolated nodes and validate Kubernetes client compatibility. Publish project lockfiles and numerical tolerances.
4. **Hardware decision** · Compare Debian and Ubuntu on the lab's actual NVIDIA and AMD devices using [the base and builder study](BASES.md). Require correct CPU and GPU results before and after a driver update. Measure onboarding against stock Debian.
5. **Release candidate** · If the comparison justifies media, feed the same profiles to Debian live-build. Test offline live sessions and installation, freeze archive snapshots, authenticate inputs against signed metadata, publish source and license records, sign checksums, and rehearse security rebuilds before public release.

## Lab results

Fresh Research 0.3.0 installs on amd64 KVM and arm64 HVF reached LightDM, passed all 17 checks and ran the CPU notebook. Both classified 347 of 360 digits correctly. See [test results](docs/TEST_RESULTS.md) for the installation method and earlier Core login tests.

## Desktop artwork

[Explore Orbit, Prism and Synapse](docs/BRAND.md#desktop-collection) · 0.3.1 wallpapers, SVG icons and optional i3 and Sway themes.

![Three bilinux desktop theme previews](docs/assets/studio.jpg)


![Ridgeline, a mint moon above violet contour mountains](assets/ridgeline.png)
