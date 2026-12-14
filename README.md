<p align="center">
  <img src="logo/logo.png" width="128" alt="Garden Berry Theme logo">
</p>

<h1 align="center">Garden Berry Theme</h1>

<p align="center">
  A vintage botanical Chrome theme with a deep wild-berry frame, a bamboo-green toolbar and a soft pastel-green New Tab Page.
</p>

<p align="center">
  <img src="https://img.shields.io/badge/manifest-v3-621e3e" alt="Manifest V3">
  <img src="https://img.shields.io/badge/version-1.0.0-c6c954" alt="Version 1.0.0">
  <img src="https://img.shields.io/badge/colors-only-e9f1c8" alt="Solid colors">
  <img src="https://img.shields.io/badge/license-non--commercial-4a1930" alt="Non-commercial license">
</p>

<p align="center">
  <img src="https://raw.githubusercontent.com/vaxicy/garden-berry-theme/main/store-assets/promo/1400x560.png" alt="Garden Berry Theme promo" width="700">
</p>

## Overview

Garden Berry is a vintage botanical garden in browser form: a deep wild-berry frame, a bamboo-green toolbar, and a soft pastel-green New Tab Page. Chrysanthemum pink and cypress green stay as accents, so the window feels planted without becoming busy.

## Design Concept

| Color | Hex | RGB | Role |
|---|---|---|---|
| Wild Berry | `#621E3E` | 98, 30, 62 | Frame |
| Bamboo | `#C6C954` | 198, 201, 84 | Toolbar |
| Pastel Green | `#E9F1C8` | 233, 241, 200 | New Tab background |
| Chrysanthemum | `#D9828D` | 217, 130, 141 | Buttons |
| Cypress | `#667436` | 102, 116, 54 | Accent |
| Ylang | `#FFEC8E` | 255, 236, 142 | Warm accent |
| Deep Berry Ink | `#4A1930` | 74, 25, 48 | Text on buttons and toolbar |

Three choices keep it balanced:

1. **Two botanical families** — yellow-green (ylang, bamboo, cypress) and berry-pink (chrysanthemum, wild berry) meet in a muted vintage palette.
2. **The dark anchor is berry, not green** — `#621E3E` holds the frame and gives pale text roughly 9.9:1.
3. **The page was softened** — the original ylang-yellow page was too saturated; the pastel green `#E9F1C8` keeps the garden feel with roughly 10:1 against berry ink.

Cypress and wild berry are only 2.32:1 apart, so cypress is used as a small accent. Chrysanthemum buttons use `#4A1930` ink (≈5.1:1) because wild berry on that pink only reaches 4.24:1.

## Features

- Pure color, no wallpaper, no textures, no gradients
- Deep wild-berry frame with a bamboo-green toolbar
- Pastel garden New Tab Page with berry ink
- Chrysanthemum buttons and a cypress-green accent
- Transparent 128×128 eight-petal flower icon
- No scripts, no permissions, no data collection

## Screenshots

| Browser | Introduction |
|:-:|:-:|
| <img src="https://raw.githubusercontent.com/vaxicy/garden-berry-theme/main/store-assets/screenshots/en/screenshot-1-browser.png" width="420" alt="Garden Berry new tab"> | <img src="https://raw.githubusercontent.com/vaxicy/garden-berry-theme/main/store-assets/screenshots/en/screenshot-2-introduction.png" width="420" alt="Garden Berry palette"> |

The first screenshot is the real installed Chrome window. Personal bookmarks, extension icons, the profile avatar and the second tab are covered with matching colours; the browser frame, native new-tab layout, window controls, AI cards and the Google wordmark stay untouched.

## Installation

### Load unpacked (development)

1. Download or clone this repository.
2. Open `chrome://extensions` in Chrome.
3. Enable **Developer mode** in the top right.
4. Click **Load unpacked** and select this folder (`garden-berry-theme`).
5. The theme is active immediately.

### Package for the Chrome Web Store

The upload zip contains `manifest.json` and `logo/logo.png`:

```
garden-berry-theme-1.0.0.zip
```

## Store listing copy

Suggested description:

> Garden Berry is a vintage botanical Chrome theme with a deep wild-berry frame, a bamboo-green toolbar and a soft pastel-green New Tab Page. Deep berry ink keeps every tab, bookmark and toolbar icon readable, with chrysanthemum-pink buttons and a cypress-green accent. Solid colors only, no wallpaper.

## Project structure

| File | Purpose |
|---|---|
| `manifest.json` | Theme definition (inlined `theme` field, solid colors only) |
| `logo/logo.png` | 128×128 transparent store icon — an eight-petal chrysanthemum |
| `store-assets/screenshots/en/screenshot-1-browser.png` | Redacted real-browser screenshot (1280×800) |
| `store-assets/screenshots/en/screenshot-2-introduction.png` | Palette introduction (1280×800) |
| `store-assets/promo/1400x560.png` | Marquee promo tile |
| `store-assets/promo/440x280.png` | Small promo tile |
| `scripts/generate-logo-vector.py` | Render logo candidates and export the 128×128 icon |
| `scripts/prepare-native-screenshot.py` | Deterministic redaction of the real screenshot |
| `scripts/generate-store-assets.py` | Render the introduction and promo tiles with Playwright |
| `LICENSE` | Non-Commercial License (English / 中文) |

## Regenerating assets

```bash
py -3 scripts/generate-logo-vector.py       # icon candidates, export SELECTED
py -3 scripts/prepare-native-screenshot.py  # redact the real screenshot -> 1280x800
py -3 scripts/generate-store-assets.py      # introduction + promo tiles
```

The redaction script covers identifying items with matching fills and copies the page avatar row by row from a clean neighbour; the promo script embeds that same redacted screenshot with no shadow or backing plate.

## License

Garden Berry Theme is released under the Non-Commercial License. See `LICENSE` for full text (English / 中文).
