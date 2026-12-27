# bilinux gallery

These are screenshots from an arm64 Debian 13 guest running the bilinux package on Apple Silicon. Open any image for the original resolution. The [keyboard guide](KEYS.md) covers the tiling sessions.

## 0.3.0 · JupyterLab

This is the [packaged notebook](NOTEBOOK.md) running on the arm64 guest. The left chart tracks training loss. The right chart shows where the two predictions lie relative to the five training observations. The final cell compares the fit with a least-squares reference.

[![JupyterLab showing the executed regression notebook, two charts and a CPU run record](screenshots/jupyterlab.png)](screenshots/jupyterlab.png)

## LightDM

The greeter uses the **Ridgeline** wallpaper and the bilinux emblem. The session chooser sits at the upper left. Select a desktop before entering your credentials. i3 is the initial default.

[![LightDM login panel with the mint and lavender bilinux emblem beside a moonlit mountain lake](screenshots/login.png)](screenshots/login.png)

## i3 · first experiment

After a normal LightDM login, Super+Enter opened xterm. This capture shows a floating terminal and the Python regression running on AArch64. Run [the same experiment](../scripts/experiment) from the source checkout.

[![Mint-edged xterm shows Python reporting predictions of 10.4 and 12.2 above the i3 wallpaper](screenshots/i3.png)](screenshots/i3.png)

## Window Maker · interference patterns

The source on the left generates the contour plot on the right. A right click on the desktop opens Window Maker’s root menu. The wallpaper here was selected with wmsetbg.

[![Window Maker dock and open root menu above a Python program and its interference plot](screenshots/wmaker.png)](screenshots/wmaker.png)

Run this in a writable directory on the Research profile, with the repository as your working directory.

```bash
MPLBACKEND=Agg python3 examples/waves.py
feh waves.png
```

The example writes `waves.png` in the current directory. It adds two circular waves with equal wavelength and plots four levels of the resulting field.

## Enlightenment · standard profile

Enlightenment’s shelf and main menu surround a wallpaper preview and a terminal showing the installed desktop versions. This uses the standard profile. A fresh interactive login may open a setup wizard.

[![Enlightenment menu, shelf and dark terminal alongside an open image viewer](screenshots/enlightenment.png)](screenshots/enlightenment.png)

## Sway · research checks

The floating foot terminal shows the [research suite](RESEARCH.md) with infrastructure checks enabled. The status bar reports CPU, RAM, remaining disk space and time.

[![Wayland terminal displaying passing research checks under Sway](screenshots/sway.png)](screenshots/sway.png)

## Capture notes

The 0.3.0 notebook ran in JupyterLab served over a private SSH tunnel and viewed in Chromium. The desktop images below it were taken on 0.2.0. The login and i3 images came from the QEMU display at 1280 × 800. Window Maker and Enlightenment ran on Xvfb with scrot. Sway ran on its headless backend with grim. Those three virtual displays were 1600 × 1000. Windows were arranged for the captures. Pygments highlighted the source code. Screenshot utilities and window positions are not default desktop settings.
