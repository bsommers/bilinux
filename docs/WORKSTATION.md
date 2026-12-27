# Validate the bilinux workstation

Use a [fresh disk installation](INSTALL.md) for each profile and architecture. The headless cloud VM carries the package lists only. Keep a snapshot before the first graphical login so you can repeat first-run prompts.

## Check the installed files

Run the following from the checkout in the guest as a regular user. If the checkout is on another machine, copy just [check-workstation](../scripts/check-workstation) and run it with Bash.

```bash
scripts/check-workstation
systemctl is-active lightdm
```

Expect four session launchers, two terminals and LightDM to pass, followed by `active`. The script checks that each packaged desktop entry points to an executable. It returns 1 for missing or unusable entries. It never launches a graphical session. Run `scripts/check-workstation --self-test` on a build host to exercise a complete fixture and one with a missing session, a broken launcher and a non-executable terminal.

## Log in to each session

At the LightDM greeter choose a session at the upper left, then enter your username and password. See the [screenshots](GALLERY.md) and [keyboard guide](KEYS.md). Save your work before each logout. For the tiling sessions, **Mod** means the modifier selected in the configuration, often the Super key. A host desktop can intercept key combinations, so capture the guest keyboard first.

| Session | First action | Return to the greeter |
| --- | --- | --- |
| i3 | Press Super+Enter twice. If you see a wizard, check that the account has the packaged configuration. Check that two terminals tile. | Mod+Shift+E and confirm. |
| Window Maker | Right-click the desktop, open the applications menu and launch a terminal. Minimize and restore it. | Use the session exit command in the root menu. |
| Enlightenment | Finish the setup wizard. Open the main menu on the desktop, start a terminal and switch virtual desktops. | Choose Log Out from the system menu. |
| Sway | Press Mod+Enter to start a terminal. Run `foot` and confirm a new tiled window opens. | Run `swaymsg exit` in the terminal. |

If Sway is missing from the greeter, log out and switch to a local text console such as Ctrl+Alt+F3. Sign in as a normal user and run `sway`. Record console success and greeter discovery separately. If startup fails, capture the virtual display model and the first error from `sway -d 2> "$HOME/sway-debug.log"`. Review that log before sharing any excerpt.

Run the [virtual display probes](GUI-TESTS.md) to distinguish launcher failures from greeter problems.

## Record the outcome

In each terminal run

```bash
printf 'desktop=%s type=%s\n' "$XDG_CURRENT_DESKTOP" "$XDG_SESSION_TYPE"
nmcli device status
getent hosts deb.debian.org
```

Expect X11 for the first three sessions and Wayland for Sway. Check keyboard input, pointer focus, display resizing, network reconnection and logout. Restart the guest and repeat login. If a session returns directly to the greeter, inspect `journalctl -b -u lightdm` before retrying.

Record the ISO digest, architecture, firmware, display adapter, session, launch method and the first failed step. Keep file checks, greeter login, console login and hardware acceleration as separate results. A fixture pass alone leaves interactive testing open.
