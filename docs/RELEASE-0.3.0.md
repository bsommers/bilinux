# bilinux 0.3.0 · Research workstation

[Handbook](README.md) · [Installation](INSTALL.md) · [Test evidence](TEST_RESULTS.md) · [Source](https://github.com/bsommers/bilinux/tree/v0.3.0)

## What changed

The Research edition now includes executable examples and acceptance checks on disk. You can start a fresh notebook or run a CPU classifier without cloning this repository. Core remains the smaller desktop selection. It now explicitly requests Python 3. Both editions install the commands and examples through the same architecture-independent package.

| Command | What it does |
| --- | --- |
| `bilinux-lab init DIRECTORY` | Copies the packaged exercises into a new private directory. Refuses to replace an existing directory. |
| `bilinux-lab check` | Runs 17 compiler, science and infrastructure checks, executes a notebook and tests a classifier. Exits on the first failing stage. |
| `bilinux-lock capture FILE` | Records installed Debian versions, architecture, kernel, profile coverage and optional input hashes. |
| `bilinux-lock verify FILE` | Compares the current system with a trusted record and prints any drift. |
| `bilinux-tools install julia` or `bilinux-tools install goose` | Downloads a pinned version for the current user after an explicit request. |
| `bilinux-tools verify julia` or `bilinux-tools verify goose` | Compares the installed files with a checked local archive. |

## First run

In a Research guest, open a terminal and run these commands as your regular account. Start in a writable parent directory. Pick a new project name if `first-study` exists.

```bash
bilinux-lab init first-study
cd first-study
bilinux-lock capture environment.json --input regression/train.py --input digits.py
/usr/bin/python3 -I regression/train.py
/usr/bin/python3 -I digits.py
bilinux-lock verify environment.json
```

The regression predicts 10.4 and 12.2 after rounding. On both lab architectures the classifier scored 96.39% accuracy on a fixed split. It accepts at least 90% accuracy and macro F1. The recorded manifest is local to the machine. Its purpose is to detect changes, so do not expect one architecture's manifest to verify on a different architecture.

For a graphical notebook, run `jupyter-lab --ip=127.0.0.1 regression/fit.ipynb` in the same directory and follow [the notebook guide](NOTEBOOK.md). To qualify the whole stack, run `bilinux-lab check` with a writable, executable temporary filesystem. Check for zero failed or missing probes, a notebook pass and the final digit metrics.

## Upgrade from 0.2.0

1. Back up data and take a powered-off snapshot. Keep an independent copy of your old installation media. Read [system operations](SYSTEM.md).
2. Build from the release checkout on the amd64 host using [the build instructions](INSTALL.md#build-from-a-checkout). Copy only the reviewed `out/bilinux-base.deb` and its expected digest to the guest. Compare hashes before installation.
3. Install the local file in the guest using `sudo apt-get install ./bilinux-base.deb`. Confirm `dpkg-query -W bilinux-base` reports 0.3.0. The package upgrade preserves existing home-directory copies. Run `bilinux-desktop` as the intended user only if templates are missing.
4. Review [the package lists](../profiles) against installed packages. Follow [Research promotion](SYSTEM.md#promote-core-to-research) for the new additions. A base package upgrade alone leaves Debian package selections unchanged.
5. Reboot after system updates. Repeat the desktop and research checks. Capture a new baseline after intentional changes and retain the prior record.

## Boundaries

These are network installers. The Debian mirror determines package versions during installation. The [environment record](LOCK.md) detects differences and cannot restore packages or recreate a frozen repository. The [Julia and Goose installers](TOOLS.md) require separate internet access and are outside dpkg inventory. Goose provider accounts, paid requests, GPU drivers, model weights, Docker daemons and cluster services are outside this release's acceptance criteria. The included numerical checks use the CPU.
