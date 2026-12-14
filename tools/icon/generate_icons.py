"""
Export the site icon from the vector master (favicon.svg in the repository root)
to every raster size the site uses.

Requirements (one time):
    pip install playwright pillow
    python -m playwright install chromium

Run from the repository root:
    python tools/icon/generate_icons.py

It writes:
    favicon.ico                 (16, 32, 48 px, for browser tabs and older browsers)
    images/icon-16.png, images/icon-32.png
    images/icon-180.png         (Apple home screen; square, since iOS rounds the corners itself)
    images/icon-192.png, images/icon-512.png   (Android / Google, used by site.webmanifest)

favicon.svg needs no fonts or internet: the letter is already a vector outline.
"""
import asyncio
import re
from pathlib import Path

from PIL import Image
from playwright.async_api import async_playwright

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
MASTER = ROOT / "favicon.svg"

SIZES = [16, 32, 48, 180, 192, 512]
SQUARE = {180}                      # exported without rounded corners


async def render() -> dict[int, Path]:
    svg = MASTER.read_text(encoding="utf-8")
    tmp = HERE / "_build"
    tmp.mkdir(exist_ok=True)
    out = {}
    async with async_playwright() as p:
        browser = await p.chromium.launch()
        page = await browser.new_page()
        for s in SIZES:
            src = svg if s not in SQUARE else re.sub(r'rx="[\d.]+"', 'rx="0"', svg)
            src = src.replace("<svg ", f'<svg width="{s}" height="{s}" ', 1)
            await page.set_viewport_size({"width": s, "height": s})
            await page.set_content(
                f'<html><body style="margin:0;background:transparent">{src}</body></html>')
            path = tmp / f"icon-{s}.png"
            await page.screenshot(path=str(path), omit_background=True,
                                  clip={"x": 0, "y": 0, "width": s, "height": s})
            out[s] = path
        await browser.close()
    return out


def main() -> None:
    files = asyncio.run(render())
    for s in (16, 32, 180, 192, 512):
        Image.open(files[s]).save(ROOT / "images" / f"icon-{s}.png")
    ico = [Image.open(files[s]).convert("RGBA") for s in (16, 32, 48)]
    ico[2].save(ROOT / "favicon.ico", sizes=[(16, 16), (32, 32), (48, 48)], append_images=ico[:2])
    for f in files.values():
        f.unlink()
    (HERE / "_build").rmdir()
    print("Exported favicon.ico and images/icon-*.png from favicon.svg")


if __name__ == "__main__":
    main()
