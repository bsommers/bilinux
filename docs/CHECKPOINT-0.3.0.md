# bilinux 0.3.0 checkpoint · 27 December 2026

Resume from main. The release tag is pending. Read the [release skill](../skills/bilinux-release/SKILL.md) and [installation checks](INSTALL-TEST.md) before running another VM.

## Verified

- Built both profiles on both architectures from [47d283e](https://github.com/bsommers/bilinux/commit/47d283e). All four installer payloads and optical boot markers passed. Keep the original images and checksums until comparison is complete.
- Both upgraded lab guests passed the 17 checks, CPU notebook and digits classifier. Predictions were 10.4 and 12.2. Both scored 347/360 with macro F1 of 0.963541. Julia ran the reference example and Goose reported its version. No provider calls were tested.
- A fresh arm64 Research disk under HVF reached LightDM and passed the same suite. The installer used extracted media with test-only answers. The login screen alone does not prove an interactive login.
- [Tooling CI](https://github.com/bsommers/bilinux/actions/runs/52063827705) passed. The subsequent checker update passed 16 local tests and revalidated the arm64 trial. It requires each named workload even when the summary reports zero failures.

## Resume

1. Inspect the existing amd64 KVM Research trial before starting another. The detached runner was still installing at checkpoint. The original serial-only experiment is separate. Keep the persistent lab guests intact.
2. Retrieve the bundle metadata and trial logs privately. Run the current checkout's `qa/check-result` on each trial, match the recorded ISO hashes with the original images and inspect both LightDM frames. The running bundles predate the final checker. Confirm the installed bilinux-base version is 0.3.0. Check that disposable guests powered off.
3. Update [test results](TEST_RESULTS.md) and the main README with observed outcomes and limitations. Run `scripts/check` and `(cd out && sha256sum -c SHA256SUMS)`. Commit and push the evidence, then verify CI for that exact revision.
4. Once the checks pass, tag v0.3.0, push the tag and archive the source. Keep private logs, modified installer data and VM disks out of distribution.
