---
name: bilinux-release
description: Build, test, and document bilinux Debian workstation releases and their amd64 KVM and arm64 HVF guest installations. Use for bilinux release qualification, triaging installer failures or improving its VM lab. Skip for unrelated Linux or general Git tasks.
---

# bilinux release qualification

Work from the bilinux checkout. The maintained commands are in its `scripts/` and `qa/` directories. Read `docs/TESTING.md` and `docs/INSTALL-TEST.md` for the relevant checks. On a checkout predating those files, identify the missing checks explicitly.

## Choose the evidence

- For a package change, inspect `package/DEBIAN/control`, `scripts/package` and both additive lists. Run `scripts/iso` then `scripts/check` on an amd64 Debian-family builder. Keep the package, kernel cache and artifacts from the same build together. The version in the boot menu comes from the package.
- For optical boot, run `scripts/smoke` and `scripts/smoke-arm` on their supported hosts. The early markers prove the installer loaded a profile. They say nothing about a finished disk.
- For a fresh Research install, use `scripts/prepare-research-test` and the generated bundle's `run-research-test`. The runner uses an isolated blank disk and private test answers. Never apply the disposable partitioning file to an existing VM, publish its modified initrd, or replace the distributable ISOs with test artifacts. Run independent architectures concurrently when authorized.
- For a desktop claim, inspect the actual post-install display with `scripts/capture-screen`. Check login separately from the Xvfb and headless Sway probes. For upgrades, preserve any existing guest state first. Refresh the base package and resolve the profile list as separate operations.
- For numerical claims, compare predictions and thresholds across CPUs. Compare `bilinux-lock` records only to the baseline for that environment. Verify optional tool archives with `bilinux-tools` separately. A version check needs no agent session or provider credentials.

## Diagnose failures

If progress stalls, inspect install.log and disk growth before restarting. An output-only serial log cannot answer a keyboard prompt. Keep the installer's private serial socket available. Use a dedicated virtio channel for workload output because a serial login prompt can interrupt the test log. Require positive completion evidence from result.log. A timeout or lost SSH connection warrants checking the same trial directory and guest process before starting another disk.

## Carry a lesson forward

For a new failure, record the release, architecture, stage, observation and minimal reproducer. Reproduce outside the original machine when feasible. Put a durable fix in the shared tool and a test for the previous failure in `tests/`. Rerun the failing stage and its downstream checks. Update the handbook and this skill only where the evidence changes future decisions. Avoid accumulating hostnames, credentials, raw logs or one-off timeouts.

Publish or tag only within the current user's authorization. Review the exact files, verify CI against the pushed SHA, and distinguish source tags from published binaries. Do not stage `out/` or lab inventories. Keep verified, failed and untested combinations separate in `docs/TEST_RESULTS.md`.
