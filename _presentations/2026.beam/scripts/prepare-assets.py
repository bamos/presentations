"""Convert bundled SVG logos to PDF when needed."""
from pathlib import Path
import pymupdf

root = Path(__file__).resolve().parents[1]
for name in ("reflection-mark", "beam-mark", "cornell-tech", "cmu-wordmark", "adobe", "chart-going-up-emoji"):
    source = root / "assets" / f"{name}.svg"
    target = source.with_suffix(".pdf")
    if not target.exists() or source.stat().st_mtime > target.stat().st_mtime:
        with pymupdf.open(source) as document:
            target.write_bytes(document.convert_to_pdf())
