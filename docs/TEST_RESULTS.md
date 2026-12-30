# What was tested

[Handbook](README.md) · [Repeat the checks](TESTING.md) · [Gallery](GALLERY.md)

## 0.4.0 development · Rootless containers

The [rootless check](RESEARCH.md#rootless-containers) passed twice on each existing Research guest (amd64 KVM and arm64 HVF) with bilinux-base 0.3.0. Both accounts had 65,536 subordinate UIDs and GIDs. Buildah 1.39.3 built a local scratch image. Podman 5.4.2 reported rootless mode, verified the image label and ran the static probe with networking disabled. Both guests reported UID and GID 1000 inside the container and exited with status zero. No tagged probe images remained.

This establishes a baseline for existing users. Fresh accounts and 0.4.0 installation media remain untested.

## 0.3.1 desktop themes

[Orbit, Prism, Synapse and restored Ridgeline](screenshots/themes-031.jpg) appear left to right, with i3 above Sway. On amd64 Ubuntu, we extracted bilinux-base 0.3.1 into a temporary directory, used fresh copies of the stock configurations and redirected session asset paths to the extracted package. Both i3 on Xvfb and headless Sway displayed all three wallpapers and returned to Ridgeline. Both restored files matched the stock templates byte for byte.

An i3 reload changed colors but kept the old wallpaper. Repeating the test with `i3-msg restart` refreshed both. Sway accepted `swaymsg reload`. The [theme instructions](BRAND.md#apply-to-i3-or-sway) and CLI now distinguish the two.

All four ISO payload checks and the amd64 Core BIOS and Research UEFI installer probes passed. A separate overlay of an existing amd64 Research VM reached the LightDM greeter. This run did not verify an interactive login, a fresh 0.3.1 installation or arm64 boot.

## 0.3.0 Research workstation

[Build source](https://github.com/bsommers/bilinux/commit/47d283e) · [Repeat the disk tests](INSTALL-TEST.md)

All four Core and Research images passed payload and optical boot checks. For the fresh Research installs we used each image's extracted kernel and initrd with test-only answers on a blank 48 GiB virtual disk with three vCPUs and 4 GiB RAM. Both systems booted from disk with bilinux-base 0.3.0. The captured screens showed LightDM. Interactive installation and login remain untested in these trials.

| Fresh disk evidence | amd64 KVM | arm64 HVF |
| --- | --- | --- |
| Named workload checks | 17/17 | 17/17 |
| CPU notebook plot and rounded predictions | Passed, 10.4 and 12.2 | Passed, 10.4 and 12.2 |
| Digits correct and macro F1 | 347/360, 0.963541 | 347/360, 0.963541 |

Both trial logs passed [the updated checker](../qa/check-result). The recorded SHA-256 digests matched the original Research images.

- amd64 `ecd0f21c9e0bfd8a9d5d5ac2eb4c6f415987c932f4e0a1e6542f5c2284882bad`
- arm64 `31efe0fc373eff620bf8c9fd1b4c9dc6266116a3724dac0ecb51e8afe895c986`

Both upgraded lab guests also passed the suite with the same rounded predictions and classifier scores. Julia ran the reference example and Goose reported its version. No provider calls were tested.

## 0.2.0 workstation

Source [fe5a0d3](https://github.com/bsommers/bilinux/commit/fe5a0d3) · [Foundation CI](https://github.com/bsommers/bilinux/actions/runs/52059744570)

| Check | amd64 | arm64 |
| --- | --- | --- |
| Core and Research payloads | Passed | Passed |
| Installer markers | Core BIOS and Research UEFI under QEMU emulation | Both under UEFI on Apple Silicon with HVF |
| Core on a fresh disk | KVM, booted to LightDM | HVF, booted to LightDM |
| Graphical login on the separate lab guest | i3 and xterm passed | i3 and xterm passed |
| Virtual display checks on the lab guest | All four sessions launched a terminal | All four sessions launched a terminal |

The clean disk tests used the Core kernel and initrd extracted from each ISO. Test-only installation answers supplied disk and account settings. Both runs checked for the first user's i3 configuration before powering off, then booted from disk. The distributed ISOs still ask for installation choices. These tests cover boot media and disk installation in separate stages.

The gallery used the arm64 lab guest. The [capture notes](GALLERY.md#capture-notes) distinguish LightDM login from isolated virtual displays. Earlier Research testing passed the CPU suite in an arm64 cloud guest after package installation. See the 0.3.0 results above for fresh Research disk tests.

## Open questions

- Repeat the full interactive install on both editions and both architectures. Retest the earlier amd64 Research UEFI stall seen on one KVM host.
- Check interactive Enlightenment, Window Maker and Sway logins, including their first-run behavior. Test sleep, reconnect, upgrades and recovery.
- Qualify hardware acceleration, GPU frameworks, Secure Boot and specific physical machines before claiming support.

For new reports include the edition, commit, ISO hash, boot method, VM resources, commands, expected result and first discrepancy. Use the [report template](../CONTRIBUTING.md#report-a-problem).

## 0.3.0 development experiment

Source [fea3173](https://github.com/bsommers/bilinux/commit/fea3173) · [Foundation CI](https://github.com/bsommers/bilinux/actions/runs/52061332473) · [Repeat the notebook](NOTEBOOK.md)

Both existing Debian 13 lab guests ran bilinux-base 0.2.0 with the Research additions. The amd64 guest was promoted from Core with APT after a powered-off snapshot. These were package-level tests on persistent guests. See the release results for separate installation checks.

| Evidence | amd64 KVM | arm64 HVF |
| --- | --- | --- |
| Workstation launcher and executable checks | 7 passed | 7 passed |
| Research suite with infrastructure version probes | 17 passed | 17 passed |
| Script and fresh Python notebook kernel | Passed, PNG rendered | Passed, PNG rendered |
| Python and PyTorch | 3.13.5 and 2.6.0+debian | 3.13.5 and 2.6.0+debian |
| CPU predictions rounded to eight places | 10.4 and 12.2 | 10.4 and 12.2 |
| Last recorded training loss | 0.7200000000000001 | 0.7200000000000001 |

The training source and input hashes agreed across both runs. The model used seed 17, double precision and 150 gradient steps. Both results passed the absolute tolerance of 1e-8. The Julia reference returned the same rounded values under Julia 1.12.5 on a separate amd64 development host. The arm64 guest also served JupyterLab over loopback. The checks do not establish GPU acceleration, a live Kubernetes deployment or Julia availability on the installation media.
