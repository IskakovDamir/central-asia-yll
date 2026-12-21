# central-asia-yll

Years of life lost by cause of death in Kazakhstan, Kyrgyzstan, Tajikistan, Turkmenistan and Uzbekistan, from registered deaths in the WHO Mortality Database, computed with [who-europe-mcp](https://github.com/IskakovDamir/who-europe-mcp).

**Read the results in [WRITEUP.md](WRITEUP.md).** A summary in Russian is in [writeup/SUMMARY.ru.md](writeup/SUMMARY.ru.md).

The write-up was revised twice on 2026-12-09 and corrected on 2026-12-21, when an earlier description of Kazakhstan's two shifts by the OECD (2018) was found and cited (amendment 9 of the plan). On the same day amendment 11 corrected a defect in the code that had valued the deaths under one year of the residual group without their neonatal and postneonatal split where another group had no deaths. It made 118 YLL calls again with each life table, changed their YLL with the WHO loss function by at most 0.03% and those with GBD's life table not at all, and changed no rank of the main analysis (`data/derived/amendment11_changes.csv`). Amendment 12, of the same day, brought the write-up in line with the manuscript in [paper/](paper/README.md), which was drafted from it and reviewed by AI agents that day: the write-up now says that the gap to the WHO European Region widened in Uzbekistan by the UN-based benchmark of completeness and concludes nothing about Kyrgyzstan's gap, and it rewords Kyrgyzstan's caveat, the first of Kazakhstan's two shifts and the reading of Uzbekistan's other circulatory deaths, and cites WHO for the exclusion of B34.2 from the COVID-19 codes. Each of the two revisions followed a review that an AI model (Claude) made at the author's request, run as a separate reviewer that was given the repository and not the reasoning behind the write-up. No human expert has reviewed the write-up yet. The first review confirmed that every table regenerates from the stored answers and found that several conclusions went further than the data. The second review reported no numeric error in the revised text and found sentences that still claimed more than the tables support. Amendments 7 and 8 of the plan list what changed, and the write-up marks everything that was found after the results as post hoc.

- [ANALYSIS_PLAN.md](ANALYSIS_PLAN.md) is the analysis plan, committed before the first stored answer was retrieved, with twelve dated amendments at its end. Amendments 4, 7, 8 and 12 are post hoc. Amendments 9, 10, 11 and 12, all of 2026-12-21, cite the earlier description by the OECD, take the deaths by age out of the manifest, correct the infant split of the residual group, and record the readings that the manuscript added after the AI reviews of its draft together with the corrections of the write-up that followed.
- [data/](data/README.md) holds the manifest of every stored server answer, the UN WPP 2024 subset and the derived tables that the write-up quotes. Its README says what the records show and do not show, what the manifest contains, and what its earlier versions in the history of this repository contain.
- [figures/](figures) holds the six figures, drawn from the derived tables by `scripts/figures.py`.
- `WRITEUP.md` and the Russian summary are rendered from the templates in [writeup/](writeup) by `scripts/render_writeup.py`. The script fills every result and every period of several years from the derived tables, tests the statements listed in [writeup/claims.csv](writeup/claims.csv) against them, and rejects numbers typed by hand outside a short list of forms. Statements outside that list are not tested. [writeup/numbers.csv](writeup/numbers.csv) gives the source of each number. CI fails if the text and the tables disagree.
- [docs/gbd-request.md](docs/gbd-request.md) says how to ask IHME for the GBD files, which are not in the repository.

## Check it

These checks need no download. They run on the tables in the repository.

```bash
uv sync --extra test --extra figures
uv run pytest -q
uv run python scripts/render_writeup.py --check
uv run python scripts/check_text.py
```

## Reproduce it

The section "Reproduce it" at the end of the write-up lists every step in order, from the pull of WHO's files through `who-europe-mcp` to the figures. The steps that use GBD files are optional: without them `scripts/sections.py` skips the life table sensitivity analysis and the GBD tables stay as committed.

## How AI was used

This analysis was made with Claude Code, an AI coding agent made by Anthropic. Claude Code wrote most of the code, ran the analysis and drafted the text. Damir Iskakov set the question, chose the sources, the periods and the comparisons, and is responsible for the content. Separate Claude agents reviewed the work, and the dated amendments record what they found. No human expert has reviewed it yet.

## Licence

Code: MIT. Derived tables and figures: computed from WHO, UN and IHME data under their terms, listed in the write-up. Any use of the GBD-derived tables or figures must carry the line "Source: Institute for Health Metrics and Evaluation. Used with permission. All rights reserved."
