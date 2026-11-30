"""Render the current deck, notes, and handout with Poppler for visual review."""

from pathlib import Path
import subprocess

from PIL import Image, ImageDraw

ROOT = Path(__file__).resolve().parents[1]

for pdf, folder, dpi in [("beam-presentation", "slides", 144),
                         ("speaker-notes", "notes", 100), ("beam-handout", "handout", 100)]:
    output = ROOT / "previews" / folder
    output.mkdir(parents=True, exist_ok=True)
    for old in output.glob("*.png"):
        if old.stem.startswith(("page-", "contact-")):
            old.unlink()
    subprocess.run(["pdftoppm", "-png", "-r", str(dpi), str(ROOT / (pdf + ".pdf")),
                    str(output / "page")], check=True)
    pages = sorted(output.glob("page-*.png"))
    w, h = (650, 950) if folder == "notes" else (800, 485)
    for first in range(0, len(pages), 6):
        sheet = Image.new("RGB", (w * 2, h * 3), "#ddd")
        draw = ImageDraw.Draw(sheet)
        for k, page in enumerate(pages[first:first + 6]):
            with Image.open(page) as im:
                im.thumbnail((w - 12, h - 30))
                x, y = k % 2 * w, k // 2 * h
                sheet.paste(im, (x + 6, y + 25))
                draw.text((x + 8, y + 5), f"{folder} {first + k + 1}", fill="black")
        sheet.save(output / f"contact-{first + 1:03}.png")
    print(f"Rendered {len(pages)} {folder} pages")
