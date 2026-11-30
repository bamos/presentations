"""Compile selected labels from the actual Beam source and render PDF/PNG previews.

Adapted from the AdvGame preview workflow.
"""

import argparse
from pathlib import Path
import re
import subprocess

import pymupdf

ROOT = Path(__file__).resolve().parents[1]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("labels", nargs="+", help="Stable labels, e.g. benchmarks")
    args = parser.parse_args()
    requested = {label for item in args.labels for label in item.split(",")}
    known = ["cover"] + re.findall(r"\\talkslide\{([^}]+)\}", (ROOT / "beam-presentation.tex").read_text())
    unknown = requested - set(known)
    if unknown:
        parser.error("Unknown slide labels: " + ", ".join(sorted(unknown)))
    selected = [label for label in known if label in requested]
    output = ROOT / "build/slide-previews"
    output.mkdir(parents=True, exist_ok=True)
    job = "preview-" + selected[0]
    log_path = output / (job + "-build.txt")
    # The selected labels live in command-line pretex, which latexmk does not
    # track as an input. Force a fresh run when reusing the first label's job.
    command = ["nice", "-n", "19", "ionice", "-c", "3", "latexmk", "-g", "-pdf",
               "-interaction=nonstopmode", "-halt-on-error", "-outdir=" + str(output),
               "-jobname=" + job, "-usepretex=\\def\\previewframes{" + ",".join(selected) + "}",
               "beam-presentation.tex"]
    with log_path.open("w") as log:
        result = subprocess.run(command, cwd=ROOT, stdout=log, stderr=subprocess.STDOUT)
    if result.returncode:
        raise SystemExit(log_path.read_text()[-6000:])
    log = (output / (job + ".log")).read_text()
    if re.search(r"Overfull|Missing character|^! ", log, re.M):
        print("Layout warning: inspect " + str(output / (job + ".log")))
    with pymupdf.open(output / (job + ".pdf")) as doc:
        assert len(doc) == len(selected), (len(doc), selected)
        for page, label in zip(doc, selected):
            with pymupdf.open() as one:
                one.insert_pdf(doc, from_page=page.number, to_page=page.number)
                one.save(output / (label + ".pdf"))
            page.get_pixmap(matrix=pymupdf.Matrix(2.3, 2.3)).save(output / (label + ".png"))
            print(f"{label}: {output / (label + '.png')}")


if __name__ == "__main__":
    main()
