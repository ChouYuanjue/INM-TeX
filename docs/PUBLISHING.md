# Building and publishing the English edition

[Back to the book](../README.md) · [Table of contents](CONTENTS.md)

## Build a local copy

The main file is [`inm.tex`](../inm.tex). From the root, run:

```sh
latexmk -interaction=nonstopmode -halt-on-error
```

To force a rebuild, add `-g`. The [latexmk configuration](../.latexmkrc) selects XeLaTeX and provides extra memory settings for the complete book. The build uses `biblatex` with Biber, `minitoc`, and the TeX packages loaded by the [preamble](../tex/preamble.tex). Under MiKTeX, latexmk needs Perl on the path. Close PDF viewers that hold a write lock before rebuilding. The generated [`inm.pdf`](../inm.pdf) is intentionally tracked; ordinary auxiliary files are not.

| File or directory | What it contains |
| --- | --- |
| [`volumes-index.tex`](../volumes-index.tex) and [`tex/volumes/`](../tex/volumes) | The parts in book order and their chapter inclusions |
| [`tex/notes/`](../tex/notes) | Individual chapters, each named by its original date |
| [`tex/frontmatter/`](../tex/frontmatter) | Epigraph, preface, and title-page material |
| [`tex/macros.tex`](../tex/macros.tex) and [`tex/note-style.tex`](../tex/note-style.tex) | Shared notation and the note, example, and theorem environments |
| [`figures/`](../figures), [`cover-art.png`](../cover-art.png), and [`images.bib`](../images.bib) | Illustrations, original cover artwork, and the bibliography resource |
| [`inm-release.json`](../inm-release.json) | Page and bookmark counts and the SHA-256 of the book and every distributed note |

## Synchronize the three publications

This repository is the source of the PDF, the note archive on the author’s site, and the 3D reader. The existing [release script](../scripts/sync_release.py) builds changed standalone notes and the entire book, validates IDs and hashes, regenerates the note archive, and refreshes the reader PDF, outline, preview packs, cached edition key, and static site.

The authenticated Windows publication environment uses MiKTeX, Perl, Python (PyMuPDF, Pillow, requests), Node.js, Git, and GitHub CLI. From the repository root, using that Python environment:

```sh
python scripts/sync_release.py
```

This prepares and validates locally. **Adding `--publish` commits and pushes release-related changes across all three repositories.** The publisher checks the saved edition and upstream branch on resumption, does not force-push, and does not incorporate unrelated staged files.

| Option | When to use it |
| --- | --- |
| `--reuse-build` | Reuse the already compiled edition |
| `--reuse-build --resume --publish` | Resume an interrupted preparation or publication |
| `--homepage` / `--book-dir` | Override the author-site and **production** 3D publishing checkouts |
| `--homepage-build` | Also run the full Next.js build |

Each release includes checksums for the book and individual notes. Standalone PDF and TeX links on the author’s site include per-file edition keys; unchanged notes retain their cached URLs. Repeating publication of an unchanged, verified edition skips the generation, builds, commits and pushes. Hosting deployments may finish after Git publication.

## Reader-facing index and artwork

[The reader’s contents](CONTENTS.md) lists chapters in the current PDF order. After an edition changes, run `python scripts/reader_contents.py` from the root with PyMuPDF installed. Page links use the 3D reader’s one-based PDF positions; the numbers printed in the index are the folios actually typeset in the book.

The header plates use the original square cover artwork and a separate title; the byline is live text in the READMEs. The mathematical plate redraws the first diagram in [When Roots Walk Around Holes](../tex/notes/N-20261030.tex): one full loop around zero in the input plane and its half-loop lift in the square-root plane. The two SVGs share geometry and differ only in their ink colors. The [original cover plate](../cover-art.png) remains in the book.
