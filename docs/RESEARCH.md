# Research workload acceptance

On 0.3.0 Research run `bilinux-lab check` as an ordinary user to run the 17 installed probes, the notebook and the [digits classifier](DIGITS.md). Record [an environment manifest](LOCK.md) before changing dependencies.

For a single end-to-end training run, follow the [PyTorch notebook walkthrough](NOTEBOOK.md). For the full profile, continue below.

After installing the Research profile, run these commands as an ordinary user from the source checkout. The script also needs its sibling `scripts/experiment`. Use a writable temporary directory that permits executing compiled programs.

```bash
scripts/check-research
scripts/check-research --infra
```

Run both on amd64 and arm64. Record the image hash, architecture, output, exit status and resolved package versions from `dpkg-query -W`. Require zero failures and zero missing dependencies for both runs.

The suite compiles and executes an integer dot product in C, C++, Fortran, Rust and Go. It checks the same regression model in R and Python, then runs NumPy matrix arithmetic, a SciPy solve, a pandas mean, a headless Matplotlib render, a scikit-learn fit and PyTorch CPU differentiation. Python probes use the system interpreter with user packages disabled. The compiler and plotting outputs live in a temporary directory.

The default run reports skipped infrastructure checks. With `--infra`, Buildah, Podman, kubectl and Nix must report local versions. This avoids creating containers, contacting a cluster or changing a Nix store. Test rootless builds, actual cluster access, interactive notebooks and GPU workloads separately using the [package plan](../PACKAGES.md).

On a development machine use `scripts/check-research --partial` to inventory gaps. Missing tools are reported but tolerated in that mode. Installed tools that fail a check still return a failing status. A partial run cannot qualify an image for release.

## Rootless containers

Run this separate check from the development checkout on each Research guest (amd64 and arm64). Log in as a regular user and confirm the account has subordinate ID ranges in both `/etc/subuid` and `/etc/subgid`. Run without `sudo` so the test exercises that user's rootless environment.

```bash
qa/rootless
```

For a guest without a checkout, stream the script from the host with `ssh guest 'bash -s' < qa/rootless`, replacing `guest` with the regular user's SSH destination.

GCC compiles a static executable that checks for UID and GID 1000 inside the container. Rootless Buildah builds an image from `scratch` using local files. Podman inspects the image and runs the executable. The workload needs no registry or internet connection.

Record the checkout revision, guest architecture, Buildah and Podman versions, output and exit status for each run. Require a successful build, inspection, UID and GID checks and cleanup with a zero exit status on both architectures.

This covers local image creation and execution. Registry pulls, container networking, persistent volumes, Docker, containerd and Kubernetes need separate tests.
