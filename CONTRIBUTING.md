# Contributing to bilinux

Start with the [architecture](docs/ARCHITECTURE.md) and [installation guide](docs/INSTALL.md). Use a fresh checkout and a disposable VM. Keep one change per pull request where practical, explain who needs it and list the targets you tested.

## Pick a change

- **Core desktop** — Edit [core.list](profiles/core.list). Check both editions because Research inherits every Core package.
- **Research tooling** — Edit [research.list](profiles/research.list). Include a small experiment with an expected result, time and resource requirements, and a reference dataset or synthetic input.
- **Packaging** — Edit [package](package) or [scripts](scripts). Keep architecture-specific behavior explicit and describe any new network access or service enabled on boot.
- **Documentation** — Run examples in the indicated shell, check relative links and distinguish proposed behavior from observed results.

Use one Debian binary package name per line, without comments or blank lines. Confirm availability on amd64 and arm64. Explain the download and installed size impact and identify any required daemon, external repository or privileged access. Prefer opt-in instructions for hardware-specific tooling. Update [package coverage](PACKAGES.md) with the change.

## Verify locally

From the checkout root on an amd64 Debian-family build host with the [dependencies](docs/INSTALL.md#build-from-a-checkout) installed, run

```bash
scripts/iso
(cd out && sha256sum -c SHA256SUMS)
scripts/smoke
```

For Apple Silicon, copy the arm64 ISOs and `scripts/smoke-arm` into a fresh directory on a Mac with Homebrew QEMU. Run `bash smoke-arm` from that directory. These probes stop after the installer reads its profile. For package or desktop changes, proceed through a [full installation](docs/INSTALL.md) and report which sessions and workloads passed. Document any skipped checks and the reason.

Keep generated media, private keys, lab inventory, provider credentials, cloud-init data and raw logs out of commits. If refreshing pinned inputs, record the upstream version, provenance and verification steps. Review the staged diff before submitting.

## Report a problem

Use the following outline in the issue or pull request. Remove identifiers and secrets from excerpts. For sensitive security reports use private reporting where available and avoid posting credentials or exploitation details publicly.

```text
Source revision and image SHA-256
Edition, architecture and firmware
Hypervisor, accelerator, virtual RAM, disk and graphics
Steps from a clean guest
Expected result
Observed result and first failing stage
Relevant sanitized log lines
Workaround and retest result
```

For scientific results include the exact package inventory, random seed, input hash, comparison tolerance and observed output. A failing result with a small reproducible example is useful even without a proposed fix.

## Retain useful lab lessons

For repeatable release work, see the [release skill](skills/bilinux-release/SKILL.md) and [VM test guide](docs/INSTALL-TEST.md). When a lab run fails, distinguish a product issue from a harness failure. Preserve a minimal, sanitized reproducer. Add a test that fails under the previous behavior, fix the shared tool and repeat the affected stage. Record evidence by architecture. Keep temporary responses, credentials, preseed overrides and private monitor paths outside published artifacts.
