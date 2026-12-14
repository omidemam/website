"""
Export the link-preview card (tools/og-card/og-card.html) to images/og-card.jpg (1200 x 630).

Requirements (one time):
    pip install playwright pillow
    python -m playwright install chromium

Run from the repository root:
    python tools/og-card/generate_og_card.py

Uses Inter and Source Serif 4 from Google Fonts, so an internet connection is needed.
After pushing, refresh LinkedIn's cached preview at https://www.linkedin.com/post-inspector/
"""
import asyncio
from pathlib import Path

from PIL import Image
from playwright.async_api import async_playwright

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
SOURCE = (HERE / "og-card.html").as_uri()
OUTPUT = ROOT / "images" / "og-card.jpg"


async def render(png: Path) -> None:
    async with async_playwright() as p:
        browser = await p.chromium.launch()
        page = await browser.new_page(viewport={"width": 1200, "height": 630})
        await page.goto(SOURCE)
        await page.evaluate("document.fonts.ready")
        await page.wait_for_timeout(300)
        await page.screenshot(path=str(png), clip={"x": 0, "y": 0, "width": 1200, "height": 630})
        await browser.close()


def main() -> None:
    png = HERE / "_og-card.png"
    asyncio.run(render(png))
    Image.open(png).convert("RGB").save(OUTPUT, quality=88, progressive=True)
    png.unlink()
    print(f"Wrote {OUTPUT.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
