# What was tested

[Handbook](README.md) · [Repeat the checks](TESTING.md) · [Gallery](GALLERY.md)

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

The gallery used the arm64 lab guest. The [capture notes](GALLERY.md#capture-notes) distinguish LightDM login from isolated virtual displays. Earlier Research testing passed the CPU suite in an arm64 cloud guest after package installation. A fresh Research ISO installation is a separate check.

## Open questions

- Repeat the full interactive install on both editions and both architectures. Retest the earlier amd64 Research UEFI stall seen on one KVM host.
- Check interactive Enlightenment, Window Maker and Sway logins, including their first-run behavior. Test sleep, reconnect, upgrades and recovery.
- Qualify hardware acceleration, GPU frameworks, Secure Boot and specific physical machines before claiming support.

For new reports include the edition, commit, ISO hash, boot method, VM resources, commands, expected result and first discrepancy. Use the [report template](../CONTRIBUTING.md#report-a-problem).
