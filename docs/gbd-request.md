# How to ask IHME for the GBD files this analysis uses

The comparison with the Global Burden of Disease Study 2023 (plan section 8) and the life table sensitivity analysis (plan section 9, item 1) need three files from the Institute for Health Metrics and Evaluation (IHME). IHME's user agreement does not allow them to be redistributed, so this repository holds none of them. This page records the request settings, so that anyone with a free IHME account can ask for the same files, and the checksums of the copies the author received, so that a new copy can be compared with them.

Every other part of the analysis runs without these files. `scripts/sections.py` skips the life table sensitivity analysis when the answers computed with IHME's life table are absent, and `scripts/yll_tables.py gbd` and `scripts/gbd_comparison.py` stop with a message.

## 1. Two exports from the GBD Results tool

Tool: https://vizhub.healthdata.org/gbd-results/ (sign-in required). Both requests use the same settings apart from the years.

| Setting | Value |
|---|---|
| GBD estimate | Cause of death or injury |
| Measure | YLLs (Years of Life Lost) |
| Metric | Number and Rate |
| Cause | All causes and every cause below it in the GBD cause hierarchy (298 causes) |
| Location | Kazakhstan, Kyrgyzstan, Tajikistan, Turkmenistan, Uzbekistan |
| Age | All ages and Age-standardized |
| Sex | Both |
| Year | first request 1991 to 1995, second request 2011 to 2023 |
| Download options | ID values and names both included |

The tool returns no age-standardised Number, so each country, year and cause has three rows. The analysis reads only the rows with metric Number, age "All ages" and sex "Both" (`src/cayll/gbd.py`).

IHME keeps a page with the settings of each request:

- years 2011 to 2023: https://vizhub.healthdata.org/gbd-results?params=gbd-api-2023-public/8f951e214445f6dec46e594ff7158ce3
- years 1991 to 1995: https://vizhub.healthdata.org/gbd-results?params=gbd-api-2023-public/c10e059f451563a420f8277966f27020

The copies the author received on 2026-12-08:

| File inside the archive | Bytes | SHA-256 | Rows |
|---|---|---|---|
| `IHME-GBD_2023_DATA-8f951e21-1.csv` | 10,441,736 | 61ee494213b6bdbf3afc2a785b2456425f3f49e7b22cdb99063c90622a80a0b3 | 58,110 (5 countries, 13 years, 298 causes, 3 rows each) |
| `IHME-GBD_2023_DATA-c10e059f-1.csv` | 4,011,156 | 56b0ccbfc024c4b698ad60f13c259bb7c7a4949d7b955ecbdefac76fd4975fa9 | 22,350 (5 countries, 5 years, 298 causes, 3 rows each) |

A new request gets a new name from IHME. `scripts/gbd_comparison.py` therefore reads every file named `IHME-GBD_2023_DATA-*.csv` under the folder it is given, and the name of a request is written nowhere in the code.

## 2. The GBD 2023 reference life table

Record: Global Burden of Disease Study 2023 (GBD 2023) Demographics 1950-2023, https://ghdx.healthdata.org/record/ihme-data/gbd-2023-demographics-1950-2023 (https://doi.org/10.6069/6HTR-RB51). On the Files tab, download "Theoretical Minimum Risk Life Table [CSV]" while signed in to an IHME account.

The copy the author downloaded on 2026-12-08 is `IHME_GBD_2023_DEMOGRAPHICS_1950_2023_TMRLT_Y2025M06D09.csv`, 549 bytes, SHA-256 9ef33b6ecfb2827323441e4e47eaa5d7a5b377eb98967395260b7dc69777e2b6. It has the header "Age,Life Expectancy" and 24 rows for exact ages 0, 1, 5 and every five years to 110. Every stored answer computed with it records this checksum.

## 3. Running the GBD steps

```bash
uv run python scripts/pull_yll.py --gbd PATH_TO_THE_LIFE_TABLE_CSV   # stores answers under data/raw/yll/gbd/
uv run python scripts/yll_tables.py gbd
uv run python scripts/gbd_comparison.py FOLDER_WITH_THE_TWO_EXPORTS
uv run python scripts/sections.py                                   # now includes the life table sensitivity analysis
```

The path of the life table goes to `who-europe-mcp` as an environment variable and is not written into `data/manifest.csv`.

## 4. Terms

IHME's Free-of-Charge Non-Commercial User Agreement (https://www.healthdata.org/Data-tools-practices/data-practices/ihme-free-charge-non-commercial-user-agreement, read on 2026-12-08) allows results built from IHME data to appear in publications such as articles, reports and websites, and does not allow the data to be redistributed. Any publication that includes or is derived from IHME data must carry this line:

Source: Institute for Health Metrics and Evaluation. Used with permission. All rights reserved.

How to cite: Global Burden of Disease Collaborative Network. Global Burden of Disease Study 2023 (GBD 2023) Results. Seattle, United States: Institute for Health Metrics and Evaluation (IHME), 2024. Available from https://vizhub.healthdata.org/gbd-results/.
