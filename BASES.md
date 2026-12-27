# bilinux base and image builder decision

Proposed for amd64 and arm64 on 2026-12-26. Start with **Debian 13 (trixie)** for CPU research and general development. Build the live workstation with **live-build**. Keep Ubuntu 24.04 LTS as the first comparison machine until the lab inventories its GPUs. Maintain one release base after that evaluation.

The priority order is hardware compatibility, repeatable experiment environments, desktop choice, then maintenance effort. A missing required GPU target disqualifies a base even if it wins on the other criteria.

| Candidate | Build path | Where it fits and what it costs |
| --- | --- | --- |
| Debian 13 | [live-build package lists](https://live-team.pages.debian.net/live-manual/html/live-manual/customizing-package-installation.en.html) and filesystem overlays | Share a small core across desktop variants. [Full support runs to August 2028, then LTS to June 2030](https://www.debian.org/releases/trixie/) with narrower coverage. Budget for project-specific compilers and language environments. |
| Ubuntu LTS | Use a stock ISO with [Subiquity autoinstall](https://canonical-subiquity.readthedocs-hosted.com/en/latest/intro-to-autoinstall.html) for the comparison install | Strong Radeon candidate. An install recipe can test the stack quickly. A custom live session would require separate image assembly and testing. |
| Fedora | [KIWI live ISO](https://packages.fedoraproject.org/pkgs/kiwi/dracut-kiwi-live/index.html) | Useful to test newer kernels, Mesa and SELinux with Buildah. Budget for frequent driver and release upgrade tests. Check the specific Fedora version against vendor matrices. |
| Enterprise RPM | [RHEL image builder](https://docs.redhat.com/en/documentation/red_hat_enterprise_linux/9/html/composing_a_customized_rhel_system_image/index) | Prefer when a cluster requires matching RHEL userspace. Check desktop dependencies and redistribution terms first. Qualify Rocky separately for each accelerator. |
| Arch | [archiso profiles and mkarchiso](https://wiki.archlinux.org/title/Archiso) | Good for testing new compositors and toolchains. Rolling updates increase the number of system changes between experiment runs. Retain dated package snapshots. |
| From source | [Linux From Scratch](https://www.linuxfromscratch.org/lfs/view/stable/chapter08/pkgmgt.html) | Valuable as a systems experiment. Taking responsibility for package tracking, security rebuilds, upgrades and installation would divert effort from the research desktop. |

## What to build

Use Debian Installer netboot media for small network installation tests. A successful installer boot only checks the boot path. For the live milestone, use a disposable Debian builder with versioned live-build configuration, separate package lists and a common desktop overlay. Boot disconnected and launch a terminal in each session. Test installation and the first installed boot separately. Evaluate [mkosi](https://github.com/systemd/mkosi) for fast bootable disk images if VM testing becomes a bottleneck. Keep the final ISO in the test matrix even then.

Record builder versions, signed archive metadata, snapshot date, resolved package versions and ISO digest. Rebuild from the same inputs twice and investigate differences before claiming reproducibility. Refresh snapshots deliberately for security updates. Lock Python, Julia and R dependencies per experiment and record container image digests alongside dataset and model revisions.

## The GPU decision

[NVIDIA's CUDA 13.5 guide](https://docs.nvidia.com/cuda/cuda-installation-guide-linux/) lists Debian 13 and Ubuntu 24.04 on amd64. Match the tested compiler and kernel to the toolkit. [AMD's ROCm 10.2 matrix](https://rocm.docs.amd.com/projects/install-on-linux/en/latest/reference/system-requirements.html) lists Debian 13 for Instinct MI300 and MI350. Its Radeon table includes Ubuntu 24.04.5 with the HWE 7.0 kernel and omits Debian. If a listed Radeon is essential, prioritize Ubuntu before committing to the live image. Vendor tables describe upstream systems and do not certify bilinux.

1. Inventory exact GPU models, firmware, Secure Boot state, required frameworks and minimum VRAM. Save the applicable vendor matrix with the results.
2. On the same machine, compare stock Debian and Ubuntu with supported host drivers. Run a pinned framework container, assert the tensor device is GPU, check matrix multiplication against a CPU reference and run a short training job. Capture throughput, peak VRAM and driver logs.
3. Update the kernel, reboot and repeat while the display session is active. Require correct results on both boots and recovery via the previous kernel. A virtual display alone cannot validate this. If neither base passes, report CPU support only until the failing combination is resolved.
