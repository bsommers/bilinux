# Operating bilinux 0.3.1

Use this guide after [installation](INSTALL.md). Commands run in Bash inside the Debian 13 guest unless a section explicitly names the host. Keep an administrative console available during upgrades. A successful SSH connection alone cannot confirm a working graphical login.

## Establish the current state

```bash
cat /etc/os-release
dpkg --print-architecture
dpkg-query -W bilinux-base
sudo dpkg --audit
sudo apt-get check
df -h / /boot
systemctl --failed
```

Expect Debian's OS identity and a separate `bilinux-base` version. Both editions install both list files. The presence of `research.list` tells you which packages the release requests. To see what is actually installed, compare the lists with dpkg.

```bash
for profile in core research; do
  printf 'Missing from %s\n' "$profile"
  while read -r name; do
    state=$(dpkg-query -W -f='${db:Status-Status}' "$name" 2>/dev/null || true)
    [[ $state == installed ]] || printf '  %s\n' "$name"
  done < "/usr/share/bilinux/$profile.list"
done
```

Missing Research additions are normal on Core. A base cloud guest may lack most of both lists. If an ISO install is incomplete, save the installer evidence from [the troubleshooting guide](INSTALL.md#troubleshooting) before changing packages.

## Capture a recovery point

1. Save notebooks, stop training jobs and flush application state. Export databases with their own backup tools. Copy project files, data, environment locks, selected home directories and local settings under `/etc` to protected storage outside the VM. Preserve owners, permissions and symlinks. Test restoration of a representative file.
2. Capture the package state below. Copy the resulting private directory to the backup location. Include the trusted base package, release digest, guest architecture, firmware and any non-default APT sources. A version list alone cannot recover packages that disappear from a mirror.
3. Power down the guest normally. On the host, take a cold snapshot or independent backup of all guest disks and any writable UEFI variable store. Include backing files when using overlays. Label it with the date and experiment. Keep an independent backup even when the hypervisor offers snapshots.

```bash
(
  set -eu
  umask 077
  record=$(mktemp -d "$HOME/bilinux-state.XXXXXXXX")
  dpkg-query -W -f='${binary:Package}\t${Version}\t${db:Status-Status}\n' > "$record/packages.tsv"
  apt-mark showmanual > "$record/manual.txt"
  apt-mark showhold > "$record/holds.txt"
  uname -r > "$record/kernel.txt"
  cp /usr/share/bilinux/*.list "$record/"
  printf 'Private inventory saved in %s\n' "$record"
)
```

## Promote Core to Research

Start from a working Core installation. Review the packaged additions and their download and disk requirements. Stop if APT proposes removals, an unexpected origin, or a change to a held package. The commands below use a Bash array to keep the entire selection in one dependency transaction.

```bash
cat /usr/share/bilinux/research.list
mapfile -t additions < /usr/share/bilinux/research.list
sudo apt-get update
sudo apt-get --simulate --no-remove install "${additions[@]}"
```

After review, in the same shell run

```bash
sudo apt-get --no-remove install "${additions[@]}"
sudo apt-get check
```

Repeat the installed-state check. Run [Research acceptance](RESEARCH.md) from the checkout as a regular user. The list is additive. Rebuilding the package, deleting a list or changing its contents leaves the installed selection unchanged. To return to an exact Core baseline, restore the pre-promotion backup in a separate VM. Removing every Research package can remove tools that were already in use before promotion.

## Maintain Debian and bilinux

Debian supplies normal package updates. Inspect configured origins with `apt-cache policy`, including entries from `/etc/apt/sources.list.d/`. Keep the guest on the intended Debian suite. Resolve mirror, clock or signature errors before proceeding. Review held packages and simulate the transaction first.

```bash
sudo apt-get update
apt-mark showhold
sudo apt-get --simulate upgrade
```

Run `sudo apt-get upgrade` after review. Inspect packages kept back with `apt-cache policy PACKAGE` and review `sudo apt-get --simulate dist-upgrade` separately for dependency changes. Reboot after a kernel change, check `uname -r`, then repeat the [workstation](WORKSTATION.md) and appropriate [research](RESEARCH.md) tests. Keep the previous working kernel until the new one passes.

bilinux 0.3.1 ships a local package. From a directory containing a reviewed `bilinux-base.deb` built from your chosen revision, inspect the metadata and contents before installing it.

```bash
dpkg-deb -f ./bilinux-base.deb Package Version Architecture
dpkg-deb -c ./bilinux-base.deb
sudo apt-get --simulate install ./bilinux-base.deb
```

For an approved newer version run `sudo apt-get install ./bilinux-base.deb`. Compare the new lists against the saved inventory. The package supplies templates and shared assets. Existing home directories and installed dependencies need separate review.

## Configuration precedence

| Layer | Ownership and behavior |
| --- | --- |
| Shared resources | The package owns the artwork, icon and `/usr/share/bilinux/status.conf`. To customize the bar, make a user copy and change the `status_command` path in the active i3 or Sway config. |
| Seat defaults | Vendor files in `/usr/share/lightdm/lightdm.conf.d/` select i3, hide the user list and enable manual login. Use `/etc/lightdm/lightdm.conf.d/90-local.conf` for site overrides. Check the final `/etc/lightdm/lightdm.conf` and inspect merged values with `sudo lightdm --show-config`. A remembered session may override the default. |
| GTK greeter | The packaged `70-bilinux.conf` under `/usr/share/lightdm/lightdm-gtk-greeter.conf.d/` supplies the background and appearance. Put local settings under `[greeter]` in `/etc/lightdm/lightdm-gtk-greeter.conf`. |
| Account templates | dpkg tracks the four files under `/etc/skel` as configuration files. Review upgrade prompts and compare local edits with proposed changes before accepting a replacement. |
| Personal preferences | Home-directory copies persist across upgrades. Run `bilinux-desktop` as the intended user to fill missing files. Check legacy paths and custom XDG locations first. See [keyboard and configuration checks](KEYS.md). |

Save work before restarting a display manager. A restart can end every active graphical session. Validate changed settings from a text console and keep a second administrative connection open until another login works.

## Recover from an interrupted change

- **Package configuration stopped.** Check disk space, `/var/log/apt/history.log` and `/var/log/dpkg.log`. Wait for any active package operation to finish. After fixing the cause, run `sudo dpkg --configure -a`. If dependencies remain broken, inspect `sudo apt-get --simulate -f install` before accepting a repair with `sudo apt-get -f install`. Repeat the initial checks.
- **Desktop login fails.** From a text console inspect `journalctl -b -u lightdm` and `sudo lightdm --show-config`. Revert the last local override or restore the affected user's saved configuration. Test a second session before changing drivers.
- **New kernel fails.** Use GRUB's advanced options to boot the last known working kernel. Record the failed kernel and inspect `journalctl -b -1 -k` if the previous boot was retained.
- **Rollback required.** Boot a restored copy with its network disconnected. Verify disk contents, package state and a known experiment. Reconcile any work created after the snapshot before switching over. Cloned disks can share machine identity, credentials and host keys.

## Local cloud VM lifecycle

On an amd64 Linux **host**, start `scripts/vm` from the checkout. It runs QEMU in the foreground. The first launch checks a pinned Debian generic image, creates a 40 GiB writable disk and prepares a NoCloud seed. The seed embeds the base package available at creation time. The cloud guest is headless. For desktop validation, use the [blank-disk installation](INSTALL.md).

In another host terminal use

```bash
scripts/ssh 'cloud-init status --wait && dpkg-query -W bilinux-base'
scripts/ssh 'python3 -' < scripts/experiment
scripts/ssh 'sudo poweroff'
```

Wait for QEMU to exit before copying the disk or restarting. Subsequent launches reuse `out/vm.qcow2` and the existing seed. A new build does not rerun first-boot provisioning. For clean comparisons use a separate checkout with a fresh output directory. Run only one default VM per host at a time because the SSH forward uses `127.0.0.1:22391`.

The SSH wrapper uses a dedicated key and records the first host key in `out/known_hosts`. Investigate changes against the guest console and disk identity. If startup stalls inspect `out/console.log` privately. For guest provisioning diagnostics use `cloud-init status --long` and `journalctl -b -u cloud-final` inside the guest.

## Privacy and evidence

Treat the output directory, VM backups and experiment inventories as private. They may contain unencrypted SSH keys, seed data, persistent credentials, dataset paths and machine identifiers. Loopback forwarding limits incoming SSH exposure. The guest still has outgoing network access through QEMU user networking. Use a dedicated isolated guest for untrusted experiments and keep private data and credentials out of images.

For a public report include the release, architecture, firmware, affected component, reproducible steps and the smallest sanitized error excerpt. Review screenshots for terminal history, usernames, IP addresses and open notebooks. Follow [the contribution guide](../CONTRIBUTING.md) before posting.
