# bilinux artwork

![bilinux · Linux for research and development](assets/logo.svg)

The two interlocking strokes form a lowercase b. Mint marks the shared base and lavender marks the tools a researcher adds. The orbital curves in the banner come from rotating a family of ellipses.

| Asset | SVG | PNG | Use |
| --- | --- | --- | --- |
| Emblem | [Square](../assets/logo.svg) | [512 × 512](../assets/logo.png) | VM icons and avatars |
| Banner | [Wide](assets/logo.svg) | [1200 × 360](assets/logo.png) | Repository and documentation |
| ![Core](assets/icons/icon-core.svg) | [Core](assets/icons/icon-core.svg) | — | Desktop profile |
| ![Research](assets/icons/icon-research.svg) | [Research](assets/icons/icon-research.svg) | — | Research profile |

Use the square mark at 32 px or larger. Keep its midnight background and inner spacing. The banner has a hand-drawn vector wordmark and a monospace caption. For a fixed caption layout use the PNG. The palette is midnight `#0b1020`, mint `#69f5cd`, lavender `#b89bff` and white `#f6f8ff`.

## Regenerate assets

Edit the SVG sources directly. If changing the emblem, copy the group with ID `emblem` into the banner in place of the existing group. From the repository root, with Inkscape and DejaVu Sans Mono installed, run

```sh
cp assets/logo.svg docs/assets/icon.svg
inkscape assets/logo.svg -o assets/logo.png
inkscape docs/assets/logo.svg -o docs/assets/logo.png
```

Check the result at 32 px for separation of the two strokes. Keep the caption legible on the wide banner and add descriptive alt text when embedding either image.

## Ridgeline

The [Ridgeline wallpaper](../assets/ridgeline.png) was generated with OpenAI image generation for bilinux. The base package installs it at `/usr/share/backgrounds/bilinux/ridgeline.png` and the vector icon at `/usr/share/icons/hicolor/scalable/apps/bilinux.svg`. Existing wallpaper choices are preserved.

To preview the image in Sway, run this inside a session.

```sh
swaymsg output '*' background /usr/share/backgrounds/bilinux/ridgeline.png fill
```

## Desktop collection

![Orbit, Prism and Synapse desktop illustrations with window colors, emblems, icons and palettes](assets/studio.jpg)

Open [the offline gallery](../assets/studio/index.html) in a browser from your checkout. Switch themes at the top. Click an emblem, icon or wallpaper link to save it. The window is an illustration. The terminal interior and fonts depend on your applications.

| Theme | Wallpaper | Focus | Secondary | Icon theme ID |
| --- | --- | --- | --- | --- |
| Orbit | [Orbital mechanics](../assets/studio/orbit/wallpaper.jpg) | Mint `#69f5cd` | Ice `#89c9ff` | `bilinux-orbit` |
| Prism | [Optical research](../assets/studio/prism/wallpaper.jpg) | Amber `#ffbd69` | Rose `#fb9aba` | `bilinux-prism` |
| Synapse | [Artificial intelligence](../assets/studio/synapse/wallpaper.jpg) | Violet `#be9bff` | Cyan `#64e7f7` | `bilinux-synapse` |

The three wallpapers were generated with OpenAI image generation. The SVG emblems and icons are editable in [the collection](../assets/studio). Each [JSON palette](../package/usr/share/bilinux/themes) defines ten colors.

### Apply to i3 or Sway

Install bilinux-base 0.3.1 or later for `bilinux-theme`. The 0.3.0 release predates this collection. As the desktop user, run the following commands. Substitute `sway` for `i3` if needed.

```sh
bilinux-theme list
bilinux-theme preview synapse i3
bilinux-theme apply synapse i3
```

In an i3 terminal, run `i3-msg restart` to refresh the wallpaper and colors. A configuration reload alone leaves the previous wallpaper in place. In Sway, press **Super+Shift+C**. To return to Ridgeline, run `bilinux-theme restore i3` or `bilinux-theme restore sway` and repeat the corresponding refresh step.

Only the selected session's stock or recognized themed configuration is replaced. If you customized it, use the preview diff against the stock template to merge just the lines you want. The greeter stays unchanged.

The icon sets are independent. Choose the matching name in your GTK icon theme selector or set `gtk-icon-theme-name=bilinux-synapse` in the existing `[Settings]` section of `~/.config/gtk-3.0/settings.ini` and restart the application. Each set supplies 16 common names and a bilinux emblem. Other names fall back to Adwaita and hicolor. Applications with bundled icons may keep their own artwork.
