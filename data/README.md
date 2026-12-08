# Data

- `manifest.csv`: one row per stored `who-europe-mcp` answer, with its path under `raw/`, SHA-256, retrieval time, tool, arguments and the WHO raw files (with their Last-Modified dates) it was computed from. The first pull, on 2026-12-08, stored 9,531 answers: 435 all-cause answers (one per country, year and sex) and 9,096 cause queries. (The commit that added the manifest gave 9,096 as the number of answers; that is the number of cause queries only.)
- `raw/` (not in the repository): the stored answers themselves. The WHO Mortality Database terms ask that anyone who wants the data be referred to WHO, so the answers are rebuilt on your machine by `scripts/pull_deaths.py`, which downloads the files from WHO through `who-europe-mcp`.
- `wpp/`: the UN World Population Prospects 2024 subset used for population and estimated deaths (CC BY 3.0 IGO), with its source in `wpp/SOURCE.md`.
