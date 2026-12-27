# Why bilinux exists

[Handbook](README.md) · [Architecture](ARCHITECTURE.md) · [Results](TEST_RESULTS.md)

A colleague sends you a notebook and a graph. Your first goal is to reproduce one number on your own machine. Before investigating the model, you need to know which interpreter ran it, which numeric libraries were loaded, and whether the CPU and GPU took different paths.

bilinux gives a lab a common starting point for that handoff. It combines a familiar Debian installation, a choice of desktops, and runnable checks that separate a broken environment from an unexpected scientific result.

## Who benefits

- **A student** can start on Core, learn one desktop and run a small example with Python. The same machine can grow into Research without replacing the desktop.
- **A researcher** can run a CPU reference on two processor families before introducing accelerators or large datasets.
- **A lab operator** can rebuild a disposable guest, inspect the requested package list and record the actual versions after installation.
- **A contributor** can change a desktop default and test it without rebuilding a kernel or maintaining a package archive.

If a lab already provisions identical Debian machines through configuration management, use the lists and checks directly. If a vendor certifies a particular OS for an accelerator, qualify that combination before adopting a derivative. The [base study](../BASES.md) explains that decision.

## Design choices

| Decision | Benefit | Cost |
| --- | --- | --- |
| Debian 13 and its existing update mechanism | Shared packages, tools and maintenance | The mirror changes between runs |
| Add Research to Core | One desktop baseline for both editions | More packages, space and update testing |
| i3 by default with three alternatives | Keyboard-first onboarding with familiar options | Four session paths need testing |
| Network installation | Small media and current mirror packages | Requires a working network throughout installation |
| CPU reference first | A portable result without a driver dependency | Gives no evidence of GPU support or speed |

## What remains the user's responsibility

The installer provisions the system. Each project owns its environment lock, input hashes, random seeds, numerical tolerance and hardware requirements. A system package inventory helps diagnose drift. It cannot recreate a removed package or a changed dataset.

Keep private work outside disposable OS disks. A VM with access to a shared folder, an SSH agent or a container socket can affect resources outside the guest. For untrusted notebooks or coding agents use a separate disposable account and guest without those connections. Review cells before running them. Keep model credentials, datasets and Jupyter access links out of screenshots and commits.

## How to evaluate the project

Give two people fresh VMs of equal size. Install stock Debian on one and bilinux on the other. Give each the [same examples](EXAMPLES.md), input data and expected outputs. Record setup time, manual changes, failed commands and the first successful run. Repeat after updates and swap operators to reduce familiarity bias.

The project earns its maintenance cost if more people can reproduce the result with fewer interventions. Publish the measurements alongside the environment records. The current tests establish functionality only. No onboarding speedup has been measured.
