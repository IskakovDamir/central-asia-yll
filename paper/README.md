# The manuscript

This folder holds a manuscript built from the analysis in this repository, prepared for submission to medRxiv as a preprint. It has not been submitted and has not been peer reviewed, and no human expert has reviewed it yet. Every page of the PDF carries the line "Draft for submission to medRxiv. Not peer reviewed." and line numbers, so that a reader can point to a line in a comment, and the title page gives the date of the draft. Comments go to the [issue tracker of this repository](https://github.com/IskakovDamir/central-asia-yll/issues). How AI was used in this work is described in the section "How AI was used" of the [README of the repository](../README.md#how-ai-was-used).

## Files

- `manuscript.template.md` is the text. Every result in it is a placeholder filled from the tables in [data/derived](../data/derived), as in the write-up.
- `manuscript.md` is the rendered text, written by `scripts/render_writeup.py`. Edit the template, never this file.
- `claims.csv` lists the statements of the manuscript that count or rank, each with the tables it is tested against.
- `references.bib` holds the references, which pandoc formats in its built-in Chicago author-date style.
- `REPORTING_CHECKLIST.md` records where the manuscript meets each item of the GATHER reporting guideline.
- `header.tex` and `filter.lua` set the layout of the PDF: A4, 11pt serif type, one and a half line spacing, line numbers, figures at the full text width and tables fitted to the page.
- `manuscript.pdf` is the PDF, with the supplementary tables after the references. `build.json` records the SHA-256 of every file the PDF was built from (the build script among them) and of the PDF itself, the mode of the build, its date and the versions of pandoc, tectonic and tectonic's bundle.

## Build the PDF

The build needs [tectonic](https://tectonic-typesetting.github.io) on the path. pandoc comes from the `pypandoc_binary` wheel, which `uv` fetches for the run.

```bash
uv run --with pypandoc_binary==1.17 python scripts/build_paper.py
```

The script renders the three documents from the tables, converts `manuscript.md` to LaTeX in `paper/build/` (not in git), compiles it with tectonic, copies the PDF here and writes `build.json`. It stops on a placeholder without a source, a claim that does not hold, a citation missing from the `.bib`, a character the font lacks, an email address in the text and an abstract of more than 300 words. tectonic writes the date in `BUILD_DATE` of `scripts/build_paper.py` where it would write the time of the run, so a rebuild from the same inputs with the same tools reproduces the SHA-256 that `build.json` records; change that date when the text changes.

For the upload to medRxiv, add `--final`: the PDF then has no draft notice and no date of the draft, and the build refuses to run while a bracketed note for the author is left in the text (see `SUBMISSION.md`).

## Check it

These checks need neither pandoc nor tectonic, and CI runs the last three.

```bash
uv run python scripts/build_paper.py --check
uv run pytest -q tests/test_paper_build.py
uv run python scripts/render_writeup.py --check
uv run python scripts/check_text.py
```

The first two fail when the Markdown, the `.bib`, the header, the filter, a figure or the PDF has changed since the last build. The third fails when `manuscript.md` no longer matches its template and the tables, and the fourth checks the writing rules of the repository in the manuscript and in the `.bib`.
