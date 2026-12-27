# Daily use

[Documentation](README.md) · [Getting started](GETTING_STARTED.md) · [Keyboard reference](KEYS.md) · [System administration](SYSTEM.md)

This guide assumes a desktop installed from a Core or Research ISO. Run commands inside the guest as your regular account. The separate cloud VM uses SSH and has no graphical login.

## Sign in and manage your account

Choose your session on the LightDM login screen before entering the password you set during installation. Use `whoami` to check the active account, `groups` to see group memberships and `passwd` to change your own password. Password prompts in a terminal usually show no characters as you type.

The same home directory follows your account across sessions. Save work under `$HOME`. Files saved inside the VM stay on its virtual disk. Copy important work to an independent backup before replacing the disk or rolling back a snapshot. In a shared lab, ask the administrator for individual accounts so each user has separate preferences and credentials.

## Choose a desktop

| Session | Good first task | How to leave |
| --- | --- | --- |
| i3 · X11 | Press **Super+Enter** twice to tile two xterms. Switch focus with **Super+arrow**. | **Super+Shift+E**, then confirm. |
| Sway · Wayland | Open foot with **Super+Enter**. Run `swaymsg -t get_outputs` to identify your displays. | **Super+Shift+E**, then confirm. |
| Window Maker · X11 | Right-click the background for the application menu. Launch a terminal, minimize it and restore it from its icon. | Use the root menu's session exit action. |
| Enlightenment · X11 | Finish the first-run setup. Open the desktop menu, start a terminal and try the virtual desktops. | Select Log Out from the system menu. |

Use [the gallery](GALLERY.md) to compare sessions. Save all work before logging out. To leave the machine briefly with applications running, use **Super+L** in the bilinux i3 or Sway configuration. Confirm that a lock screen appears. In other sessions use the session lock command when available, or save and log out.

## Organize a coding session

1. On workspace 1 open two terminals. Use **Super+B** before the next window for a horizontal split or **Super+V** for a vertical split.
2. Move the focused terminal to workspace 2 with **Super+Shift+2**. Follow with **Super+2** and start a long-running job there. Switching workspaces leaves processes running.
3. Press **Super+D** for the launcher. Type an installed command and press Enter. Press Escape to cancel. For commands that print results or require input, open a terminal first.
4. Toggle fullscreen with **Super+F**. Return to the editor with **Super+1**. Save before using **Super+Shift+Q** to close a window.

The [keyboard guide](KEYS.md) covers layouts and configuration checks. These shortcuts require the bilinux templates. If the host intercepts Super, use the VM viewer's keyboard capture feature.

On Research, `tmux new -s lab` starts a persistent terminal session. Press **Ctrl+B**, release, then press **D** to detach. Use `tmux attach -t lab` to return. A reboot ends the session. Save checkpoints for work that must survive a shutdown. See [examples](EXAMPLES.md) for project workflows.

## Start a research project

Run `bilinux-lab init first-study` from your home directory. Open `first-study/regression/fit.ipynb` with JupyterLab. The [first-run walkthrough](RELEASE-0.3.0.md#first-run) explains how to record the environment and compare a second run.

## Get online

A VM normally sees an Ethernet adapter even when the host uses Wi-Fi. Check its state, routing and name resolution separately.

```bash
nmcli device status
ip route show default
getent hosts deb.debian.org
```

An active interface, a default route and a returned address are useful signs. If NetworkManager reports `unmanaged` but the other checks work, another network service may own the connection. Avoid changing that interface during a remote session.

- **No adapter** — Confirm that the VM has a connected virtual NIC. For a local test, start with NAT and DHCP.
- **No default route** — Check the guest address with `ip -br address` and confirm that DHCP is enabled on the virtual network.
- **Names fail to resolve** — Inspect `nmcli device show` for DNS servers and check the host's network. Record the error before changing settings.
- **Guest has a real wireless adapter** — Use `nmcli device wifi list`, then `nmcli --ask device wifi connect "your network name"`. Replace the quoted name and enter the password at the prompt.

## Restore desktop defaults

If only some templates are missing, run `bilinux-desktop` as your regular user. It fills missing files and leaves existing files and symlinks alone. Log out and sign back in. The helper is quiet when there is nothing to add.

For a broken i3 configuration, back up that file alone and let the helper replace it. For Sway, change `wm=i3` to `wm=sway`. This example assumes a standard home-directory layout. If you manage dotfiles with symlinks, repair them through your dotfile manager instead.

```bash
(
  set -eu
  wm=i3
  file="$HOME/.config/$wm/config"
  test -f "/etc/skel/.config/$wm/config"
  test -f "$file" && ! test -L "$file" || exit 1
  backup=$(mktemp -d "$HOME/bilinux-recovery.XXXXXX")
  echo "Saving previous configuration in $backup"
  mv "$file" "$backup/config"
  bilinux-desktop
)
```

Check the new file with [the appropriate parser](KEYS.md#check-edits) before reloading with **Super+Shift+C**. If needed, copy your saved file back to its original location. For terminal preferences, compare `~/.Xresources` or `~/.config/foot/foot.ini` with the corresponding file under `/etc/skel`.

## Recover a failed login or boot

**If one session fails**, try another from the greeter. i3 is a useful fallback when Wayland graphics fail. If Sway is missing from LightDM, follow [the local console walkthrough](WORKSTATION.md#log-in-to-each-session).

**If every session returns to the greeter**, use the VM viewer to send **Ctrl+Alt+F3** to the guest. Sign in at the text console. Check available space and inspect the current boot's display-manager log.

```bash
df -h / "$HOME"
systemctl is-active lightdm
journalctl -b -u lightdm -n 40 --no-pager
```

Limited accounts may see only part of the journal. Ask an administrator for the relevant lines. If the disk is full, copy large results to a backup and verify the copy before freeing space. Avoid restarting LightDM while another user has unsaved work. Type `exit` to leave the text console.

**If the installer reappears**, eject the ISO and select the installed virtual disk. If an update caused a boot failure, try an earlier kernel from GRUB's advanced options if one is available. Preserve a copy of the powered-off disk before rollback. A snapshot restore discards changes made since the snapshot. See [system administration](SYSTEM.md) for maintenance.

## Report a problem

Record the edition, ISO checksum if available, architecture from `dpkg --print-architecture`, package version from `dpkg-query -W bilinux-base`, session and exact steps. Include the first useful error. Remove usernames, network names, addresses, keys and tokens before sharing excerpts. The [report template](../CONTRIBUTING.md#report-a-problem) helps distinguish installation, login and application failures.
