This repository contains the slides behind [my](http://bamos.github.io) major
presentations with a [CC-BY](http://creativecommons.org/licenses/by/4.0/) license.
The code in here produces the website [here](https://bamos.github.io/presentations/)
to view them.

![](https://user-images.githubusercontent.com/707462/174943502-3e50162b-09a0-4e34-b7c2-c203d8729fce.gif)

The navbar and shared styles come from the [main website's Jekyll includes](https://github.com/bamos/bamos.github.io/tree/main/_includes).
Edits there appear here on the next presentations build. The slide layouts live in `_layouts/` in this repo.

`list.md` renders the presentation list and introduction at `/presentations/list.html`.
The main website loads its `data-presentation-content` block directly, preserving
the titles, years, links, order, and spacing. `/presentations/` opens that website
view. Individual slide pages and PDFs keep their existing URLs.
The list uses the same compact ordered-list format as the website's Code tab.

Publish `list.html` before the website change that consumes it, then enable the
index redirect. The website consumes the incoming view link and clears its hash;
tab and biography choices are not saved in the URL.

## PDF updates

Copy the final slide PDF into `_presentations/` using the filename referenced by
its Markdown entry. Rebuild and visually check the source deck first. Commit the
PDF and any intended entry changes, leaving unrelated local files untouched.

## Link checks

Run `python3 check-urls.py` to check presentation metadata and local files.
The checker extracts links from plain text, Markdown, and HTML, falls back to
GET when HEAD fails, and retries temporary server errors. Cloudflare browser
challenges are reported as unverified warnings for manual review; other failures,
including missing files and HTTP 404s, fail the check.
Run `python3 -m unittest discover -s tests -v` for the offline regression tests.

## Montage and video overview

`make-overview.py` produces an all-slide PNG montage and a silent 1080p MP4.
The video shows four slides at a time in reading order, matching the older
animation scripts. Each group stays on screen for one second by default. The
last group is padded with white space, and slide proportions are preserved.

Install the rendering tools on macOS:

```sh
brew install poppler imagemagick ffmpeg
```

Run from this directory, with Python 3:

```sh
python3 make-overview.py _presentations/2026.advgame.pdf \
  ~/tmp/2026.11.19.advgame.mp4
```

This writes `~/tmp/2026.11.19.advgame.mp4` and
`~/tmp/2026.11.19.advgame.montage.png`. Use `--seconds 2` for a slower overview.
The output directory is created if needed; intermediate images use a temporary
directory that is removed after rendering. Existing files at the chosen output
paths are replaced. Keep generated videos and montages outside this repository.
