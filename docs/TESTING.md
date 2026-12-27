# Testing bilinux

Run from the repository root on an amd64 Debian-family machine with the [workflow dependencies](../.github/workflows/foundation.yml) installed. The builder needs internet access for its first run. Checks and boot probes use local files. Run as an ordinary user.

```sh
scripts/iso
scripts/check
scripts/smoke
```

## What each check establishes

- **Build** fetches the Debian installer inputs and verifies the expected hashes. If a cached hash differs, check the URL and upstream provenance before replacing the affected input. A mirror may retire an older image.
- **Payload check** validates shell and Python syntax, runs the regression example, and rejects invalid or repeated package names across Core and Research. It compares the five artifact digests against the manifest and checks that the base package ships both profiles. For each ISO it inspects boot catalog entries, compares the kernel and initial ramdisk with cached Debian inputs, and extracts the appended archive to compare the embedded package and installer selections. Keep `out/cache` until this completes.
- **Boot probes** use two diskless amd64 QEMU guests. Each must reach its installer marker within 180 seconds. Look in `out/core-boot.log` and `out/research-boot.log` if a marker is missing. These tests leave disk partitioning untouched.

The Foundation workflow runs these steps on pushes and pull requests. It does not publish any output files. Only run the scripts on trusted local builds. Checksums detect changed bytes, and release authentication still requires signed metadata.

## Arm64 and installation tests

On Apple Silicon, copy `scripts/smoke-arm` and the two arm64 ISOs into the same scratch folder, change to that folder, and run `bash smoke-arm`. It expects Homebrew QEMU and HVF. Confirm both markers and retain the firmware version with the test results.

Before a release, install each profile on each architecture using a blank virtual disk. Follow [the VM lab](../VM.md). Remove the ISO, reboot, and verify the package version, installed profiles, desktop sessions and [workloads](../PACKAGES.md). Record firmware, image hash, package versions and failures. Boot markers only establish that the installer read the early command.

## Handbook and example checks

Run `scripts/check-docs` and `scripts/check-examples` from the checkout root without building media. The first checks local Markdown links, simple heading anchors and shell block syntax. The second compiles the Python examples and notebook code cells, and rejects saved execution output. Both run inside `scripts/check` in Foundation CI. They leave external URLs and live scientific dependencies unchecked.

For an execution test run `scripts/check-notebook` as a normal user in a Research guest. It launches a local kernel, executes trusted source and checks for a plot and known predictions. See [the walkthrough](NOTEBOOK.md). Avoid running it on an unreviewed checkout.

## Research release checks

`python3 -m unittest discover -s tests -v` exercises manifest drift, invalid paths, portability, archive corruption, installation conflicts and file changes. Optional tool tests use a temporary home and small test archives. The fixture contains no vendor executable and makes no network requests. Run these checks as a normal user.

For each installed Research guest, run [the packaged first-run sequence](RELEASE-0.3.0.md#first-run), then `bilinux-lab check` and repeat verification. Test the [optional tools](TOOLS.md) separately with an empty user tool directory. Validate their version output before trying the Julia reference. A Goose version check needs no provider or credentials.

## Repeat a full disk test

[Prepare an isolated Research trial](INSTALL-TEST.md) for the target architecture. The bundle records the ISO digest and adds test answers only inside its disposable trial directory. The guest writes results through a dedicated virtio channel. Inspect the [display capture](SCREENSHOT.md) separately. Run `python3 -m unittest discover -s tests` to exercise the manifest, archive, HMP and contradictory-result regression cases without a VM.
