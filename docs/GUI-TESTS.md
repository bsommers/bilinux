# Virtual display tests

Use a disposable Debian 13 guest with the [Core profile](../profiles/core.list). These tests start actual desktop processes. Run them as a regular user in the guest, including over SSH.

```bash
sudo apt-get install python3 dbus-daemon xvfb xauth x11-utils
scripts/check-gui
```

Copy the script to a file on the guest if the source checkout is elsewhere. To rerun one or more sessions, use `python3 scripts/check-gui i3 wmaker` or `python3 scripts/check-gui enlightenment sway`. The full suite expects four PASS lines. Any failed session makes the command return a nonzero status.

Each test uses its own temporary home, runtime directory, session bus and process group. Each has a 45-second limit. Failures include a short log excerpt. The script shuts down the test group and removes its temporary home after each probe.

| Session | Evidence required |
| --- | --- |
| i3, Window Maker, Enlightenment | On a private Xvfb display, the manager publishes a self-referencing EWMH support window and an xterm with the test title appears in the X window tree. |
| Sway | The software-rendered headless compositor reports an active output and a foot client with the test application ID appears in the Sway tree. |

The i3 probe uses the packaged configuration. Sway uses the packaged configuration, and foot validates the packaged palette. The probes allow each window manager to initialize without human interaction. Record [interactive session checks](WORKSTATION.md) separately for the login screen, first-run prompts, keyboard, display resizing, logout and hardware acceleration.
