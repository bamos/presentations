"""Use the same Source Sans Pro family as the AdvGame-derived slide theme."""

from pathlib import Path
import subprocess

from matplotlib import font_manager


FONT_FAMILY = "Source Sans Pro"
# These OpenType fonts use CFF outlines. Type 3 embeds vector glyphs without
# incorrectly declaring their font data as TrueType (PDF font type 42).
PDF_FONT_TYPE = 3
font_directory = Path(subprocess.check_output(
    ["kpsewhich", "SourceSansPro-Regular.otf"], text=True).strip()).parent
for variant in ("Regular", "Bold", "RegularIt", "BoldIt"):
    font_manager.fontManager.addfont(font_directory / f"SourceSansPro-{variant}.otf")
