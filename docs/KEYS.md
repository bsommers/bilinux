# bilinux keyboard guide

The 0.2.0 templates pair [i3](../package/etc/skel/.config/i3/config) on X11 with xterm and [Sway](../package/etc/skel/.config/sway/config) on Wayland with foot. Both use the **Super** key (Mod4, usually the Windows key). On a Mac, check how the hypervisor maps Command and capture the guest keyboard. These shortcuts apply only when the bilinux templates are active.

## First minute

Press **Super+Enter** twice. A mint edge marks the focused terminal. Press **Super+Shift+2** to send it to workspace 2, then **Super+2** to follow. Press **Super+D**, type a program name and press Enter. Escape dismisses the launcher. Sway uses XWayland for dmenu.

| Shortcut | Action |
| --- | --- |
| Super+Enter | Open the session terminal |
| Super+D | Run a command through dmenu |
| Super+arrow | Move focus |
| Super+Shift+arrow | Move the focused window |
| Super+B or Super+V | Choose a horizontal or vertical split for the next window |
| Super+W or Super+S | Show tabs or a stack |
| Super+E | Return to a split layout or change split direction |
| Super+F | Toggle fullscreen |
| Super+Shift+Space | Toggle floating |
| Super+Space | Switch focus between floating and tiled windows |
| Super+1 through Super+0 | Select workspaces 1 through 10 |
| Super+Shift+digit | Send the window to that workspace |
| Super+Shift+Q | Close the focused window |
| Super+L | Lock with i3lock or swaylock |
| Super+Shift+C | Reload the compositor or window manager configuration |
| Super+Shift+E | Ask for confirmation before logging out |

## Existing accounts

The package places templates in `/etc/skel`. Accounts created before installation may use their original settings. To copy only missing files, run as the desktop user in Bash. Check for an existing `~/.i3/config` or custom XDG configuration directory before adopting these paths.

```bash
bilinux-desktop
```

Log out and sign in again. In i3, use `xrdb -merge ~/.Xresources` to apply the [xterm palette](../package/etc/skel/.Xresources) to new terminals without logging out. In Sway, open a new foot process after changing [foot.ini](../package/etc/skel/.config/foot/foot.ini). Both terminals keep 10,000 lines of scrollback.

## Check edits

Run the relevant check before reloading. An error points to a file and line to review. The Sway check uses a headless backend for validation.

```bash
i3 -C -c "$HOME/.config/i3/config"
WLR_BACKENDS=headless WLR_RENDERER=pixman sway -C -c "$HOME/.config/sway/config"
foot -C -c "$HOME/.config/foot/foot.ini"
```

From a terminal inside the matching session, run `i3-msg reload` or `swaymsg reload`. Verify the top bar, terminal, launcher and wallpaper. If the background stays dark, check that `/usr/share/backgrounds/bilinux/ridgeline.png` exists and that feh (i3) or swaybg (Sway) is installed. See [workstation validation](WORKSTATION.md) for login tests.
