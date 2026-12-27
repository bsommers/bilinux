# Record a research environment

bilinux 0.3.0 includes `bilinux-lock`, an offline comparison tool for Debian systems with Python 3.11 or newer. It reads the local dpkg database, running kernel and selected files. No administrator privileges, package downloads or credentials are required.

## Record and verify

With the package installed, run the following from the repository root. Use an unchanged machine and quiet inputs while recording. Keep the temporary directory path to inspect the result.

```bash
lab=$(mktemp -d)
cp examples/regression/train.py "$lab/"
printf 'x,y\n0,1\n1,4\n2,4\n3,8\n4,8\n' > "$lab/samples.csv"
bilinux-lock capture "$lab/experiment.json" --profile research \
  --input "$lab/train.py" --input "$lab/samples.csv"
bilinux-lock verify "$lab/experiment.json"
```

The example records the training program and a separate copy of its five sample pairs. It does not execute the program. Copy the directory as a unit to compare another machine. Verification resolves stored input paths relative to the manifest. To try the utility from a source checkout, substitute `package/usr/bin/bilinux-lock` for `bilinux-lock`.

## Scope and interpretation

- Both profiles record **all installed Debian packages** keyed by name and architecture, including dependencies and unrelated extras. A changed package outside your chosen profile still produces a difference.
- `--profile core` checks the desktop selection. The default `research` adds Research packages. The manifest records requested and missing names separately. A warning about missing packages allows diagnosis of partial machines. Matching two incomplete environments does not qualify either for release.
- Native Debian architecture and running kernel release must match exactly. Compare machine-specific manifests separately for amd64 and arm64. Verify equivalent scientific results using [the workload checks](RESEARCH.md).
- Repeat `--input` for regular files beneath the manifest directory. File contents are streamed into SHA-256. Paths that escape the directory are rejected. Include project dependency locks, scripts and data explicitly. Virtual environments, binaries outside dpkg, local configuration, firmware and hardware capabilities are outside automatic coverage.
- Capture creates a private JSON file and refuses to overwrite an existing one. Choose another filename for a later run. Names, versions, paths, hashes and comparison output can reveal private information. Review them before sharing. Use a trusted baseline because anyone able to edit a manifest can change its expectations.

## Exit status

| Status | Meaning | Action |
| --- | --- | --- |
| 0 | Capture completed or the environment matches | Check any missing-package warnings before proceeding. |
| 1 | Recorded and current state differ | Inspect the unified diff. A minus line represents the baseline and a plus line represents the current machine. |
| 2 | Invalid arguments, unreadable inputs or capture error | Check the path, permissions, package database and manifest format. |

The manifest stores evidence for comparison. Restoring exact versions requires separately retained packages, data and [backups](SYSTEM.md). For development, run `python3 -m unittest discover -s tests -p test_lock.py` on a Debian-family host.
