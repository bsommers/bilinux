# bilinux handbook

[Project home](../README.md) · [Desktop gallery](GALLERY.md) · [Test evidence](TEST_RESULTS.md) · [Roadmap](ROADMAP.md) · [Process isolation research](ISOLATION.md)

[0.3.0 release notes](RELEASE-0.3.0.md) · [Notebook](NOTEBOOK.md) · [Digits](DIGITS.md) · [Environment records](LOCK.md) · [Julia and Goose](TOOLS.md)

For a first trial, run the Python example before building images. For an installed workstation, begin at chapter 4.

| Chapter | Question | Read |
| --- | --- | --- |
| 1 | Is this the right system for my lab? | [Purpose and limits](PURPOSE.md) |
| 2 | Which edition do I need? | [Getting started](GETTING_STARTED.md) and [package inventory](../PACKAGES.md) |
| 3 | How do I build and install it? | [Installation and troubleshooting](INSTALL.md) |
| 4 | How do I work here? | [User manual](USER.md), [shortcuts](KEYS.md) and [session walkthroughs](WORKSTATION.md) |
| 5 | How do I reproduce a result? | [Worked examples](EXAMPLES.md), [PyTorch notebook](NOTEBOOK.md) and [research acceptance](RESEARCH.md) |
| 6 | How do I maintain or recover a machine? | [System administration](SYSTEM.md) and [virtual machines](../VM.md) |
| 7 | How does the distribution fit together? | [Architecture](ARCHITECTURE.md) and [base selection](../BASES.md) |
| 8 | Can I trust a build or contribute a fix? | [Build checks](TESTING.md), [disk test](INSTALL-TEST.md), [capture tool](SCREENSHOT.md), [desktop probes](GUI-TESTS.md), [artwork](BRAND.md) and [contributing](../CONTRIBUTING.md) |

## Where commands run

**Build host** means the amd64 Debian-family machine holding this checkout. **Guest** means the OS inside the VM. Commands starting with `scripts/` or `examples/` assume the repository root on the machine where you run them. The installed base package also supplies copies of the research exercises. Use `bilinux-lab init DIRECTORY` to work without a checkout.

**Version scope.** The [0.3.0 tag](https://github.com/bsommers/bilinux/tree/v0.3.0) freezes the workstation sources. This handbook on main can include later development examples. Debian mirrors and project dependencies change independently. Record all three versions for experiments.
