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
