"""
Export the omidemam.com site icon (tools/icon/icon.svg.html) to every size the site uses.

Requirements (one time):
    pip install playwright pillow
    python -m playwright install chromium

Run from the repository root:
    python tools/icon/generate_icons.py

It writes:
    favicon.ico                 (16, 32, 48 px, for browser tabs)
    images/icon-16.png, images/icon-32.png
    images/icon-180.png         (Apple home screen; square, since iOS rounds the corners itself)
    images/icon-192.png, images/icon-512.png   (Android / Google, used by site.webmanifest)

The icon uses the Source Serif 4 font from Google Fonts, so an internet connection is needed.
"""
import asyncio
from pathlib import Path

from PIL import Image
from playwright.async_api import async_playwright

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]                     # repository root
SOURCE = (HERE / "icon.svg.html").as_uri() + "?export"

SIZES = [16, 32, 48, 180, 192, 512]
SQUARE = {180}                             # sizes exported without rounded corners


async def render() -> dict[int, Path]:
    out = {}
    tmp = HERE / "_build"
    tmp.mkdir(exist_ok=True)
    async with async_playwright() as p:
        browser = await p.chromium.launch()
        page = await browser.new_page()
        await page.goto(SOURCE)
        await page.evaluate("document.fonts.ready")
        for s in SIZES:
            radius = 0 if s in SQUARE else 15
            svg = await page.evaluate(f"icon({s}, 's{s}', {radius})")
            await page.set_viewport_size({"width": s, "height": s})
            await page.evaluate(
                "svg => { document.body.innerHTML = svg; return document.fonts.ready; }", svg)
            await page.wait_for_timeout(200)
            path = tmp / f"icon-{s}.png"
            await page.screenshot(path=str(path), omit_background=True,
                                  clip={"x": 0, "y": 0, "width": s, "height": s})
            out[s] = path
        await browser.close()
    return out


def main() -> None:
    files = asyncio.run(render())
    images = ROOT / "images"
    for s in (16, 32, 180, 192, 512):
        Image.open(files[s]).save(images / f"icon-{s}.png")
    ico = [Image.open(files[s]).convert("RGBA") for s in (16, 32, 48)]
    ico[2].save(ROOT / "favicon.ico", sizes=[(16, 16), (32, 32), (48, 48)], append_images=ico[:2])
    for f in files.values():
        f.unlink()
    (HERE / "_build").rmdir()
    print("Icons written to favicon.ico and images/icon-*.png")


if __name__ == "__main__":
    main()
