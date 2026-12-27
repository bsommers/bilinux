# Your first bilinux session

[Documentation](README.md) · [Installation](INSTALL.md) · [Daily use](USER.md) · [Examples](EXAMPLES.md)

Start here to try a Debian 13 desktop in a disposable VM. If you already have a login screen, skip to [your first terminal](#open-your-first-terminal).

## Choose a path

| Goal | What to use |
| --- | --- |
| Try the window managers | Core ISO. Includes i3, Sway, Window Maker and Enlightenment. |
| Compile code, use JupyterLab or run scientific Python | Research ISO. Includes the Core desktop and [additional tools](../profiles/research.list). |
| Inspect the base package over SSH | [Headless VM](#try-the-base-package-over-ssh). This uses a separate cloud image and has no desktop. |
| See the desktops before committing time | [Screenshot gallery](GALLERY.md). |

The ISOs are **network installers**. They download the selected software during installation. For this experimental release use a fresh virtual disk and keep your host disks detached.

## Build and install

**On the build host** use an amd64 Debian-family machine with internet access. The same build produces both guest architectures. From a directory where you keep source checkouts, run

```bash
sudo apt-get update
sudo apt-get install git python3
git clone https://github.com/bsommers/bilinux.git
cd bilinux
python3 scripts/experiment
```

This small Python regression should predict **10.4 and 12.2**. Keep the result for comparison with a guest. You can stop here to explore [the examples](EXAMPLES.md) without building any images.

Follow [Build from a checkout](INSTALL.md#build-from-a-checkout) to install the remaining dependencies, build the ISOs and check their hashes. Then run `scripts/check` from the repository root. This inspects both profiles on both architectures. An error here warrants investigation before booting.

**On the virtualization host** create a VM with two CPUs, 4 GiB RAM, a blank 64 GiB virtual disk and networking with DHCP. Select the ISO for the **guest CPU**. For example, choose `out/bilinux-core-amd64.iso` for a typical Intel or AMD VM, or `out/bilinux-research-arm64.iso` for a Research VM on Apple Silicon.

Follow [Create the guest](INSTALL.md#create-the-guest) through first reboot. Write down the username you create. Eject the ISO when installation finishes so the next boot starts from the virtual disk.

## Open your first terminal

**Inside the installed guest**, select i3 in the login screen's session menu and sign in with your installer account. Press **Super+Enter**. Super usually means the Windows key. Make sure your VM captures the keyboard.

![An i3 session with the bilinux wallpaper and terminals](screenshots/i3.png)

Check the identity of the machine you're using.

```bash
whoami
dpkg --print-architecture
dpkg-query -W bilinux-base
printf 'Session type: %s\n' "$XDG_SESSION_TYPE"
```

Expect your username, `amd64` or `arm64`, the installed bilinux package version and `x11` for i3. Seeing Debian in `/etc/os-release` is expected. If the shortcuts are missing, see [Restore desktop defaults](USER.md#restore-desktop-defaults).

## Complete a small task

Open a second terminal with **Super+Enter**. Both editions include the standard Debian tools needed to create a small record of the environment.

```bash
mkdir -p "$HOME/lab"
run=$(mktemp -d "$HOME/lab/run.XXXXXX")
dpkg-query -W > "$run/packages.tsv"
(cd "$run" && sha256sum packages.tsv > SHA256SUMS && sha256sum -c SHA256SUMS)
echo "$run"
```

Look for `packages.tsv: OK`. The printed directory contains the installed package versions and a checksum for later comparison. Press **Super+Shift+2** to send this terminal to workspace 2, then **Super+2** to follow it. On Research, continue with [worked examples](EXAMPLES.md).

Before switching desktops, save your work and press **Super+Shift+E** to confirm logout. Pick another session at the greeter. [Daily use](USER.md) covers the differences.

## Try the base package over SSH

This is an independent path for amd64 Linux. On the host, use an existing checkout with [build prerequisites](INSTALL.md#build-from-a-checkout). Add the VM tools, then launch the guest in the foreground.

```bash
sudo apt-get install cloud-image-utils openssh-client
scripts/vm
```

From a second host terminal in the same checkout, wait for SSH to start and run

```bash
scripts/ssh 'cloud-init status --wait && dpkg-query -W bilinux-base'
scripts/ssh 'python3 -' < scripts/experiment
scripts/ssh 'sudo poweroff'
```

The numerical check should report predictions of **10.4 and 12.2**. A connection refusal during early boot can be temporary. Check `out/console.log` and retry after SSH starts. Subsequent launches reuse `out/vm.qcow2`. Keep the whole `out/` directory private because it also contains the guest key.

For deeper checks, see [system administration](SYSTEM.md) and [test coverage](TESTING.md).
