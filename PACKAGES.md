# bilinux package profiles

Use [core](profiles/core.list) alone for the desktop or combine it with [research](profiles/research.list) for the workstation. Every listed name appeared in the [Debian 13 main amd64 index](https://deb.debian.org/debian/dists/trixie/main/binary-amd64/Packages.xz) during planning. All names also matched the [arm64 index](https://deb.debian.org/debian/dists/trixie/main/binary-arm64/Packages.xz). This index check establishes availability only. Record resolved versions and disk use from each install.

## Desktop checks

The Debian archives contain these session files. Verify each with a fresh home directory, open a terminal, reconnect networking, log out and switch sessions. Use i3 as the initial compatibility target.

| Session | Package providing entry | Entry |
| --- | --- | --- |
| Enlightenment | enlightenment-data | xsessions/enlightenment.desktop |
| Window Maker | wmaker-common | xsessions/wmaker.desktop |
| i3 | i3-wm | xsessions/i3.desktop |
| Sway | sway | wayland-sessions/sway.desktop |

Check LightDM's Wayland session discovery and test Sway from a local text console with virtio graphics if the greeter omits it. Verify GPU acceleration separately on hardware.

## Research checks

- Compile and run a small program in C, C++, Fortran, Rust and Go. Run an R linear model. Test NumPy matrix multiplication, scikit-learn fitting and a PyTorch CPU backward pass in JupyterLab on loopback. Keep additional Python dependencies in project virtual environments.
- Build a local scratch image with rootless Buildah and inspect it with Podman. Verify subordinate UID and GID ranges for new users. Test Nix store access as an ordinary user before enabling any shared caches.
- Check the cluster version before using the bundled kubectl (1.32.3 in the inspected index). [Kubernetes supports kubectl within one minor version of the API server](https://kubernetes.io/releases/version-skew-policy/). Provide a matched client per lab where necessary.

## Opt-in work

- Evaluate Debian's docker.io and containerd together in an isolated VM. Test daemon startup, build and run, then test a separate Kubernetes node using containerd's CRI. Keep node services off the desktop. Add [K9s](https://github.com/derailed/k9s/releases) with a read-only test context.
- Assume Goose means the [AI coding agent](https://github.com/aaif-goose/goose). Test it as an unprivileged user with a disposable workspace and no embedded provider keys. Use [the optional installer](docs/TOOLS.md) for pinned Julia and Goose binaries. Commit a separate Julia project environment manifest when using additional packages.
- The inspected index lacks exact packages named goose, julia and k9s. Before distribution, pin upstream versions, verify artifacts, check redistribution rights and assign update ownership. Keep GPU-specific frameworks and model weights in separate, versioned environments.
