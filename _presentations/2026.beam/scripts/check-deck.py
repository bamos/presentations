"""Check fresh slides, embedded notes, handout, and benchmark values.

Adapted from AdvGame's checks without a second, manually maintained slide list.
Visual inspection is still required for layout and diagram correctness.
"""

import hashlib
import json
from pathlib import Path
import re

import pymupdf
from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
source = (ROOT / "beam-presentation.tex").read_text()
labels = re.findall(r"\\talkslide\{([^}]+)\}", source)
assert len(labels) == len(set(labels)), "Duplicate slide label"
assert len(re.findall(r"\\speak\{", source)) == len(labels), "Slide/notes mismatch"
snm = (ROOT / "build/beam-presentation.snm").read_text()
rendered = dict((k, int(v)) for k, v in re.findall(r"\\beamer@slide \{([^<>}]+)\}\{(\d+)\}", snm))
assert rendered == {"cover": 1, **dict(zip(labels, range(2, len(labels) + 2)))}, "Slide order mismatch"

deck = pymupdf.open(ROOT / "beam-presentation.pdf")
notes = pymupdf.open(ROOT / "speaker-notes.pdf")
handout = pymupdf.open(ROOT / "beam-handout.pdf")
assert len(deck) == len(labels) + 1, "Cover/slide pagination mismatch"
text = "\n".join(page.get_text() for page in notes)
assert [int(n) for n in re.findall(r"\bSlide (\d+)\.", text)] == list(range(1, len(labels) + 1))
embedded = []
for page in notes:
    headings = [int(n) for n in re.findall(r"\bSlide (\d+)\.", page.get_text())]
    # Match full-slide dimensions: headings/ToC can also contain vector icons.
    objects = [xref for xref, name, invoker, bounds in page.get_xobjects()
               if invoker == 0 and re.fullmatch(r"Im\d+", name)
               and abs(pymupdf.Rect(bounds).width - deck[0].rect.width) < .1
               and abs(pymupdf.Rect(bounds).height - deck[0].rect.height) < .1]
    assert len(headings) == len(objects), f"Missing/extra slide in notes page {page.number + 1}"
    for number in headings:
        expected = " ".join(deck[number].get_text().split())
        assert expected in " ".join(page.get_text().split()), f"Embedded content differs from slide {number}"
    embedded.extend(headings)
assert embedded == list(range(1, len(deck)))

# Check the actual rendered citations as well as their source keys. A build
# can succeed when a misspelled metadata key silently expands to empty text.
reference_source = (ROOT / "styles/references.tex").read_text()
work_keys = set(re.findall(r"\\defwork\{([^}]+)\}", reference_source))
with Image.open(ROOT / "assets/book-emoji.png") as book:
    book_digest = hashlib.md5(book.convert("RGB").tobytes()).digest()
citation_count = 0


def expand_inputs(text):
    """Include shared figure source when checking a slide's visible citations."""
    return re.sub(r"\\input\{([^}]+)\}",
                  lambda match: expand_inputs((ROOT / match[1]).read_text()), text)


for number, block in enumerate(re.split(r"\\talkslide\{[^}]+\}", source)[1:], 1):
    visible = expand_inputs(block.split(r"\speak{", 1)[0])
    keys = [key.strip() for group in re.findall(r"\\paperrefs?\*?\{([^}]+)\}", visible)
            for key in group.split(",")]
    direct_keys = re.findall(r"\\workref\{([^}]+)\}", visible)
    assert set(keys + direct_keys) <= work_keys, f"Unknown citation on slide {number}: {keys + direct_keys}"
    inline_books = len(re.findall(r"\\bookref\{", visible))
    grouped_books = len(re.findall(r"\\slideref\{", visible))
    expected_books = len(keys) + inline_books + grouped_books
    rendered_books = sum(info["digest"] == book_digest
                         for info in deck[number].get_image_info(hashes=True))
    assert rendered_books == expected_books, f"Missing/extra citation icons on slide {number}"
    citation_count += expected_books

for name, doc in [("slides", deck), ("notes", notes)]:
    for page in doc:
        if name == "slides":
            assert abs(page.rect.width / page.rect.height - 16 / 9) < .002
        for x0, y0, x1, y1, *_ in page.get_text("words"):
            assert x0 >= -1 and y0 >= -1 and x1 <= page.rect.width + 1 and y1 <= page.rect.height + 1, \
                f"Text outside {name} page {page.number + 1}: {(x0, y0, x1, y1)}"
for name in ["beam-presentation", "speaker-notes"]:
    log = (ROOT / f"build/{name}.log").read_text()
    assert not re.search(r"Overfull|undefined references|Reference .+ undefined|Missing character|^! ", log, re.M), \
        f"Inspect {name}.log for overflow or unresolved content"

assert len(handout) == (len(deck) + 3) // 4
for i, page in enumerate(handout):
    assert abs(page.rect.width - 2 * deck[0].rect.width) < .1
    assert abs(page.rect.height - 2 * deck[0].rect.height) < .1
    for j in range(i * 4, min((i + 1) * 4, len(deck))):
        assert deck[j].get_text().splitlines()[0] in page.get_text(), f"Handout missing page {j + 1}"

data = json.loads((ROOT / "figures/evaluations.json").read_text())
chart = pymupdf.open(ROOT / "build/figures/benchmark-summary.pdf")
values = [float(x) for x in re.findall(r"(?<![\w.])[-+]?\d+(?:\.\d+)?(?![\w.])", chart[0].get_text())]
pos = 0
checked = 0
for benchmark in data["benchmarks"]:
    row = [float(model[benchmark["key"]]) for model in data["models"] if model[benchmark["key"]] is not None]
    while pos <= len(values) - len(row) and values[pos:pos + len(row)] != row:
        pos += 1
    assert pos <= len(values) - len(row), f"Missing/misordered benchmark row: {benchmark['label']}"
    pos += len(row)
    checked += len(row)
result = {"slides": len(labels), "notes_pages": len(notes), "embedded_slides": len(embedded),
          "handout_pages": len(handout), "benchmark_values_checked": checked,
          "rendered_citations_checked": citation_count,
          "text_bounds": "pass", "build_overflows": 0}
(ROOT / "build/validation.json").write_text(json.dumps(result, indent=2) + "\n")
print(json.dumps(result, indent=2))
