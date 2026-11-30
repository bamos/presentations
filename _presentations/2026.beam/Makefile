LATEXMK ?= latexmk
PYTHON ?= $(firstword $(wildcard .venv/bin/python) python3)
.PHONY: all assets speaker-notes handout check previews preview beam-presentation.pdf speaker-notes.pdf
all: beam-presentation.pdf speaker-notes.pdf beam-handout.pdf

speaker-notes: speaker-notes.pdf
handout: beam-handout.pdf
assets:
	$(PYTHON) scripts/prepare-assets.py

build/figures/benchmark-summary.pdf: scripts/plot-evaluations.py scripts/plot_style.py figures/evaluations.json
	$(PYTHON) scripts/plot-evaluations.py

build/figures/pretraining-index.pdf: scripts/plot-external-evaluations.py scripts/plot_style.py figures/pretraining-index.json
	$(PYTHON) scripts/plot-external-evaluations.py

FIGURES := build/figures/benchmark-summary.pdf build/figures/pretraining-index.pdf
beam-presentation.pdf: assets $(FIGURES)
	$(LATEXMK) -pdf -interaction=nonstopmode -halt-on-error -outdir=build beam-presentation.tex
	cp build/beam-presentation.pdf $@

speaker-notes.pdf: beam-presentation.pdf
	$(LATEXMK) -pdf -jobname=speaker-notes -usepretex='\def\speakerscript{1}' -interaction=nonstopmode -halt-on-error -outdir=build beam-presentation.tex
	cp build/speaker-notes.pdf $@

beam-handout.pdf: beam-presentation.pdf scripts/make-handout.py
	$(PYTHON) scripts/make-handout.py beam-presentation.pdf $@

preview: assets $(FIGURES)
	$(PYTHON) scripts/preview-slide.py $(SLIDE)

check: all
	$(PYTHON) scripts/check-deck.py

previews: all
	$(PYTHON) scripts/render-review.py
