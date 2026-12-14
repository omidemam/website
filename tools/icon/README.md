# Site icon

The site icon is a vector master that the other sizes are exported from.

- **`favicon.svg`** (repository root) is the master icon: a "submerged" Œ (O + E) with a waterline. The letter is Source Serif 4 Bold converted to a vector outline, so the file needs no fonts. Modern browsers (Chrome, Edge, Firefox) use it directly, so it's sharp at any size. Colors are the `stop-color` / `fill` values inside it.
- **`generate_icons.py`** exports the raster versions from it: `favicon.ico` (for Safari, older browsers and Google) and `images/icon-16/32/180/192/512.png`.
- **`icon.svg.html`** previews the icon at several sizes. Open it in a browser.

## Re-export after editing favicon.svg

```
pip install playwright pillow
python -m playwright install chromium
python tools/icon/generate_icons.py
```

Run it from the repository root, then commit and push. Browsers cache icons, so check in a private window.
