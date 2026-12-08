# central-asia-yll

Years of life lost by cause of death in Kazakhstan, Kyrgyzstan, Tajikistan, Turkmenistan and Uzbekistan, from registered deaths in the WHO Mortality Database, computed with [who-europe-mcp](https://github.com/IskakovDamir/who-europe-mcp).

**Read the results in [WRITEUP.md](WRITEUP.md).**

- [ANALYSIS_PLAN.md](ANALYSIS_PLAN.md) is the analysis plan, committed before any number was computed, with six dated amendments at its end. Amendment 4 is marked as post hoc.
- [data/](data/README.md) holds the manifest of every stored server answer, the UN WPP 2024 subset and the derived tables that the write-up quotes.
- [figures/](figures) holds the six figures, drawn from the derived tables by `scripts/figures.py`.
- `WRITEUP.md` is rendered from [writeup/WRITEUP.template.md](writeup/WRITEUP.template.md) by `scripts/render_writeup.py`, which fills every number from the derived tables; [writeup/numbers.csv](writeup/numbers.csv) gives the source of each number, and CI fails if the write-up and the tables disagree.

## Reproduce

```bash
uv venv && uv pip install -e ".[test,figures]"
uv run pytest
uv run python scripts/render_writeup.py --check
```

Rebuilding the stored answers from WHO's files and the full pipeline are described at the end of the write-up. The GBD comparison needs files from IHME that its user agreement does not allow to be redistributed.

## Licence

Code: MIT. Derived tables and figures: computed from WHO, UN and IHME data under their terms, listed in the write-up. Any use of the GBD-derived tables or figures must carry the line "Source: Institute for Health Metrics and Evaluation. Used with permission. All rights reserved."
