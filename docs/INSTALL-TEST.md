# Repeat the Research disk test

[Testing](TESTING.md) · [Build instructions](INSTALL.md) · [Release skill](../skills/bilinux-release/SKILL.md)

This test exercises installation, reboot and CPU workloads. Use [the boot probes](TESTING.md) separately to verify GRUB and optical media. The runner boots the kernel and initrd extracted from a Research ISO. It appends test-only Debian Installer answers and a first-boot service. Normal media remain interactive.

**The test answers erase /dev/vda.** Run the provided harness only on a supported host. It creates its own blank disk in a fresh, private trial directory. Never use the test initrd with existing disks or distribute it. The runner takes no disk path. The test user has a locked password.

## 1. Prepare a bundle

On the amd64 Linux builder, use a trusted checkout. Run once per desired architecture.

```bash
scripts/iso
scripts/prepare-research-test amd64
scripts/prepare-research-test arm64
```

The final line of each preparation command names a new directory under `out/`. Preserve the directory as a unit. Its `source.sha256` records the source media digest and `checksums` covers the bundle inputs. These hashes identify the tested inputs and detect transfer errors. They do not authenticate code from another party. Transfer only the generated directory to a private folder on its matching host. The whole build output can contain VM keys.

## 2. Run from that directory

Use an x86_64 Linux host with KVM and qemu-system-x86_64, or Apple Silicon with HVF and Homebrew QEMU under `/opt/homebrew`. Both hosts need Bash, cpio, gzip, Python 3, qemu-img, internet access to Debian and room for a 48 GiB sparse disk. The VM uses 4 GiB RAM and three virtual CPUs. Keep the parent path short for Unix sockets.

```bash
bash run-research-test
```

Keep the terminal open or use a persistent terminal session. Each run creates a new `trial.*` directory, checks its inputs and installs on the newly created disk. The harness accepts the US layout only when the expected question and option are visible. It stops waiting for installer completion after 30 minutes.

## 3. Read the evidence

| Artifact | Evidence |
| --- | --- |
| `install.log` | Look for the initial profile marker and `DESKTOP-INSTALLED`. The latter requires first-user configuration and creation of the test service. |
| `boot.log` | Serial output from booting the installed system with the installer detached. |
| `result.log` | The separate virtio port records a regular user's checks. Require `BILINUX-PASSED`, matching package state, notebook success and classifier metrics. |
| `boot.ppm` | Review the display manually for LightDM. This cannot prove login. See [screen capture](SCREENSHOT.md). |

The runner requests shutdown, then checks for the final marker. It retains the disk for local diagnosis. A failed trial can be large. Confirm the VM has stopped and preserve useful evidence before discarding a trial. Never commit test disks or unreviewed screenshots.

If a stage fails, record the source hash, CPU, firmware, stage and sanitized error. Check the last prompt before assuming the network is slow. If the result file stays empty, check the virtio port and systemd service on a disposable copy. Do not count a missing result as a pass. See [the release workflow](../skills/bilinux-release/SKILL.md) for turning a recurring failure into a regression test.

## Review and reuse

From the bundle directory, run `python3 check-result trial.XXXXXXXX` with the actual trial path. To re-evaluate an earlier trial, run `qa/check-result /path/to/bundle/trial.XXXXXXXX` from a reviewed checkout. The checker needs the containing directory's `architecture` and `source.sha256` and the trial's `install.log` and `result.log`. It checks for ordered installation markers, a single unambiguous result, profile verification, all 17 individual checks, notebook execution, the architecture and both classifier thresholds. The summary contains only the source digest, architecture and scores. Independently review the frame and match the digest to the checkout's build. Logs alone cannot establish provenance.

A serial login prompt interrupted the first test harness's output after its infrastructure checks. The current harness gives the guest a virtio serial port named `org.bilinux.result` so the guest login service and the checker do not compete for the terminal. The console is still useful to diagnose installer questions.

To keep the release skill available across sessions, use the reviewed [bilinux-release skill](../skills/bilinux-release/SKILL.md) in this repository. Install a copy of its containing folder under your Codex skills directory, keeping its `agents/` metadata. Review changes before updating the installed copy. The skill invokes tools from the current checkout. No private VM inventory is stored with it.
