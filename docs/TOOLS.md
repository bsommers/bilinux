# Optional Julia and Goose CLI

Run as an ordinary user on Debian amd64 or arm64 with Bash, curl, ca-certificates, GNU coreutils, tar, gzip and diffutils. Choose either tool independently.

```sh
bilinux-tools install julia
bilinux-tools install goose
export PATH="$HOME/.local/bin:$PATH"
bilinux-tools verify julia
bilinux-tools verify goose
```

Installation downloads a GNU/Linux archive over HTTPS and checks its SHA-256 before extraction. Pins come from the [Julia 1.13.5 release index](https://julialang-s3.julialang.org/bin/versions.json) and [Goose 1.64.0 release asset digests](https://api.github.com/repos/aaif-goose/goose/releases/tags/v1.64.0). Review both architectures' digests when updating versions in `package/usr/bin/bilinux-tools`.

Each version has its own directory under `~/.local/share/bilinux/tools`. The installer keeps the archive there. Offline verification checks the archive, compares the installed tree against a fresh extraction and checks the executable and link. Allow temporary space for a second extracted copy. Neither command starts Goose, uses provider keys or installs project dependencies.

The installer preserves existing commands. For an upgrade, inspect the link in `~/.local/bin` and unlink it only if it belongs to the old bilinux installation. Repeat install to activate the new version. For removal, unlink the corresponding bilinux command and delete its version directory after checking the path.

## Verify in a fresh shell

```bash
"$HOME/.local/bin/julia" --version
"$HOME/.local/bin/goose" --version
```

Expect Julia 1.13.5 and Goose 1.64.0. To run a numerical comparison, create a new project with `bilinux-lab init julia-study` and run `"$HOME/.local/bin/julia" --startup-file=no julia-study/regression/reference.jl`. Expect `[10.4, 12.2]`.

Goose is the coding agent CLI. Running an agent can send prompts and project content to the configured provider and incur charges. Choose the provider, workspace access and spending policy separately. bilinux starts no agent service. For an evaluation, use a disposable workspace in a separate guest without personal credentials or access to private research.
