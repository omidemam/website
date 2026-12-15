# Link-preview card

`images/og-card.jpg` is the picture shown when someone shares a link to the site (LinkedIn, Slack, WhatsApp, X, email apps).

- **`og-card.html`**: the card design (photo, name, position, website, water waves, site icon bottom-right). Open it in a browser to preview it, and edit the text or colors directly in it.
- **`generate_og_card.py`**: exports it to `images/og-card.jpg`.

```
pip install playwright pillow
python -m playwright install chromium
python tools/og-card/generate_og_card.py
```

Run it from the repository root, then commit and push. To refresh LinkedIn's cached preview, use https://www.linkedin.com/post-inspector/
