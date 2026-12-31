---
name: golden-38-ui
description: Generate and apply a four-colour UI palette from one brand colour using the 38% rule. Use for Golden 38, golden-angle colour palettes, the designwithbr reel, or deriving a coordinated accent, light and dark theme from a single seed for an app, website, dashboard or design system. Check text and control contrast and provide reusable tokens.
---

# Golden 38 UI

## Start from the brand

Use the user's opaque sRGB hex colour first, then the project's primary brand token. Resolve aliases and inspect the current theme before editing. If neither exists, use the reel preset as a clearly labelled starting point for a demonstration. For a brand-specific deliverable with no identifiable seed, ask for the colour. Respect existing semantic status colours, layouts and interactions.

## Generate the palette

Run the bundled Python 3 helper relative to this skill's directory. Quote hex values in shell commands.

```sh
python3 scripts/palette.py --reel
python3 scripts/palette.py --seed '#00897B'
python3 scripts/palette.py --seed '#00897B' --format css
python3 scripts/palette.py --check '#FFFFFF' '#2477F2'
```

Use the exact published preset for requests to match [Bilal Raza's reel](https://www.instagram.com/reel/DhkqEjlI1SG/). Its main, accent, light and dark are respectively `#2477F2`, `#B3F224`, `#A5C4F2` and `#0E2D5C`. For a fresh calculation use HSV (HSB) in sRGB. Start each variant independently from the original seed.

| Role | Calculation | UI starting point |
| --- | --- | --- |
| Main | Preserve the input | Primary action, brand mark, active navigation |
| Accent | Subtract the golden angle (about 137.508°) from hue, wrap modulo 360°, preserve S and V | One focal highlight or selection marker |
| Light | Multiply S by 0.38, preserve H and V | Selected row, quiet panel or hero background |
| Dark | Multiply V by 0.38, preserve H and S | Heading ink, deep surface or navigation bar |

Use the decreasing hue direction to reproduce the example's blue-to-lime turn. The reel rounds the turn to 38%. For an explicitly literal 38% rotation, add `--literal` to a seed command (subtract 136.8°). Round RGB channels only at the end. Calculating from the published blue yields `#A4C3F2` for light, slightly different from the published preset. Keep both modes distinct.

## Apply the colours

- Map the four base colours and their paired `on-*` foregrounds to existing semantic tokens. Prefer the platform's native format, such as CSS custom properties, Android colour resources or Compose colours. Keep overrides for individual states separate from the base palette.
- Let neutral surfaces provide space around the accent. For the reel's look, combine a light feature area, dark headings, a main action and a small accent detail. In dark mode, check text against the deep surface and use visible focus and selection markers.
- Inspect the output under realistic content. Low-saturation seeds can produce nearly identical hues. Very dark seeds can produce dark “light” swatches. Preserve the seed, flag collisions, and use an outline, label, checkmark or neutral surface. Label any extra colour as an adaptation.
- For a palette request, give the hex values, roles and readable label colours. For implementation, update the requested UI and test the actual states. Avoid touching unrelated screens. Preserve project typography, spacing and motion unless asked to change them.

## Verify each pairing

Check normal text at 4.5:1, large text at 3:1, and meaningful control boundaries, icons and state indicators at 3:1 against adjacent colours. Use the unrounded pass flags. The helper checks solid opaque pairs only. For transparency, gradients, imagery or layered controls, check the worst rendered background under the content. Test hover, pressed, selected and focus states where applicable. Pair colour with another cue for important information.

For example, white on the preset main measures 4.20:1. Use black for normal button text (5.00:1) or retain white on a separate darker button fill after checking it. Report any changes to the published colours and any unverified states. Limit claims to the pairs actually checked.

Refer to W3C's [text contrast](https://www.w3.org/WAI/WCAG22/Understanding/contrast-minimum.html) and [non-text contrast](https://www.w3.org/WAI/WCAG22/Understanding/non-text-contrast.html) criteria for exceptions.
