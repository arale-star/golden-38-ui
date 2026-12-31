# Golden 38 UI

Turn a single brand colour into a four-colour UI palette. Use the skill in an AI coding assistant or run the Python tool directly to get CSS variables, JSON tokens and contrast checks. The tool runs locally with the Python 3 standard library.

## Try the skill

Clone this repository into a folder named `golden-38-ui` in your assistant's skills directory. Keep [SKILL.md](SKILL.md), `agents/`, `assets/` and `scripts/` together.

> Use $golden-38-ui with #00897B to style a tide forecast app. Give me Android colours for the forecast button, selected date and night panel. Check each label against its background.

## Run the generator

From the repository root, run any of these commands with Python 3.8 or newer.

```sh
# Generate JSON from a brand colour
python3 scripts/palette.py --seed '#00897B'

# Export CSS custom properties
python3 scripts/palette.py --seed '#00897B' --format css

# Use the exact palette from the original demonstration
python3 scripts/palette.py --reel

# Check foreground and background contrast
python3 scripts/palette.py --check '#FFFFFF' '#2477F2'
```

## Example palette

The `--reel` preset preserves the four swatches in [Bilal Raza's 38% colour demonstration](https://www.instagram.com/reel/DhkqEjlI1SG/). The generator pairs each fill with a readable label.

| Role | Fill | Label | Contrast | Example |
| --- | --- | --- | --- | --- |
| Main | `#2477F2` | `#000000` | 5.00:1 | Primary action |
| Accent | `#B3F224` | `#0E2D5C` | 10.10:1 | Highlight |
| Light | `#A5C4F2` | `#0E2D5C` | 7.61:1 | Selected row |
| Dark | `#0E2D5C` | `#FFFFFF` | 13.56:1 | Navigation bar |

Use the generated pairs together in CSS.

```css
.primary-action {
  background: var(--g38-main);
  color: var(--g38-on-main);
}
```

## How the 38% rule works

Start each variant from the original HSV colour. Rotate the hue backwards by the golden angle (about 137.508°) for the accent. For the light variant, keep 38% of the original saturation. For the dark variant, keep 38% of the original brightness. Use `--literal` with `--seed` for a rotation of exactly 38% of a turn (136.8°).

The calculated light variant of `#2477F2` is `#A4C3F2`. Use the preset for the published `#A5C4F2`. Grey seeds can produce repeated colours.

The contrast checks cover opaque sRGB pairs. Check actual UI states and backgrounds separately, especially for text on images, gradients or translucent surfaces. See the W3C guidance for [text](https://www.w3.org/WAI/WCAG22/Understanding/contrast-minimum.html) and [non-text elements](https://www.w3.org/WAI/WCAG22/Understanding/non-text-contrast.html).

## License

[MIT](LICENSE)
