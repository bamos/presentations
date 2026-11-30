# Post-training Beam

[Slides](../2026.beam.pdf) · [Technical report](https://arxiv.org/abs/2611.26358) · [Figure credits](SOURCES.md)

Install Python 3 and LaTeX with `pdflatex`, `latexmk`, and `sourcesanspro`, then run:

```sh
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
make
```

Edit `beam-presentation.tex` for slides and speaker notes. `make` builds the
slides, notes, and four-slide handout. Run `make check` to validate them, or
`make previews` to render previews (requires Poppler).
