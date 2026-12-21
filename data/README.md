# Data

This page says what each file holds, what the records of the analysis show and what they do not show.

## The manifest

`manifest.csv` has one row per stored `who-europe-mcp` answer, 33,381 in all, with these columns:

- `path`: where the answer is stored under `raw/` on the author's machine.
- `sha256`: the SHA-256 of that stored file.
- `retrieved_at`: when the call was made (UTC).
- `tool`: the tool that was called.
- `query`: the fields that identify the call, as JSON: the country, year, sex and cause, or the measure and its settings. For a YLL call they are the country, year, sex, cause group and life table.
- `arguments_sha256`: the SHA-256 of the full arguments of the call, written as JSON the way Python's `json.dumps(arguments, sort_keys=True)` writes them (sorted keys, `", "` and `": "` as separators) and encoded as UTF-8.
- `source_files`: the WHO raw files the answer was computed from, each with its Last-Modified date. It is empty for the YLL and SDR answers.

The rows are 9,531 answers for deaths by age (435 all-cause answers, one per country, year and sex, and 9,096 cause queries), 7,785 answers for the List 1 categories of the latest windows, 30 answers for WHO/Europe's death rates, 627 answers for nervous system codes, and 7,704 YLL answers with each of the two life tables. (The commit that added the manifest gave 9,096 as the number of answers; that is the number of cause queries only.)

**What earlier versions of the manifest held.** The arguments of the 15,408 calls of `compute_years_of_life_lost` are the registered deaths in each age group, the deaths of unspecified age and, where it was known, the split of infant deaths, for every cause group, country, year and sex. They are derived from the WHO Mortality Database, whose terms ask that anyone who wants the data be referred to WHO. From 2026-12-08 to 2026-12-21 the manifest held them as text in a column `arguments`. The current version holds the query and the hash in place of that column (amendment 10 of the plan). **The earlier versions of the file remain in the repository's history, with the deaths by age in them.** An earlier version of this page said that the repository held a manifest and derived tables with counts and ratios only, which was not true of that column.

**Checking a rebuild.** The pull scripts rewrite `manifest.csv` in the working tree, and `uv run python scripts/check_manifest.py` compares the stored answers under `raw/` with the manifest of the last commit. For a YLL call the same hash means that the same deaths by age were passed to the tool, so the script shows which country, year, sex and cause group differ when WHO has revised its data. For the other tools the arguments are the query, and the hash adds nothing to it. On 2026-12-21 the script found all 33,381 calls unchanged on the author's machine, where the answers are stored. Later that day amendment 11 of the plan made 236 YLL calls again (118 with each life table, all of them for the residual group), and against the manifest as it stood before, the script listed these 236 calls as changed and no other. `derived/amendment11_changes.csv` lists them.

**What the hash does not hide.** Someone who tries out the possible deaths by age of a call can find the ones that give its hash, and the derived tables give each call's total deaths and YLL, which narrows the search. This works for calls with few deaths: of the 15,408 calls, 52 hold five deaths or fewer, 150 hold ten or fewer and 390 hold twenty or fewer. The full deaths by age are in the repository's history in any case.

## The stored answers

`raw/` is not in the repository. It holds the stored answers themselves, and the scripts rebuild them on your machine by downloading the files from WHO through `who-europe-mcp`. `raw/sdr/` holds WHO/Europe's age-standardised death rates from the European mortality database (HFA-MDB) for the 15 measures of plan section 7, item 3, stored on 2026-12-08: each measure's metadata and its values for the five countries and the WHO_EURO and CARINFONET averages, both sexes, 1985 on. Last years with data in HFA-MDB at that date: Kazakhstan and Kyrgyzstan 2022, Tajikistan 2017 (with no years from 2006 to 2015), Turkmenistan 2013, Uzbekistan 2019 (with no years from 2006 to 2008), CARINFONET 2019, WHO European Region 2022.

## What the records show and do not show

- **Hashes.** Each stored answer includes its retrieval time, and the WHO answers also include the time the server downloaded the raw file, so the SHA-256 of the stored file (`sha256`) covers those times. A new pull gives other hashes even when WHO's data are unchanged. The hashes tie the derived tables to the copies on the author's machine (all 33,381 stored files matched the manifest on 2026-12-09), and nobody else can reproduce them. What can be reproduced is the derived tables and, from unchanged WHO files, the hashes of the arguments (`arguments_sha256`), which hold no time.
- **WHO's raw files.** The stored answers record each file's name, Last-Modified date, size and ETag as WHO's server sent them, and no checksum, although plan section 10 promised one. `derived/sources.csv` collects what they record. The SHA-256 values below were computed on 2026-12-09 from the copies in the server's cache on the author's machine, whose sizes and download times are the ones in the stored answers.

| File | Last-Modified | Bytes | Downloaded (UTC) | SHA-256 of the cached copy |
|---|---|---|---|---|
| morticd09.zip | Wed, 02 Sep 2026 04:38:47 GMT | 13,511,573 | 2026-12-08T07:20:28Z | 71c96f66c67f0ae8fb0da942e9ba1a0b050b6d60450c58997c49fe6ba16f9b6f |
| morticd10_part1.zip | Wed, 02 Sep 2026 04:38:46 GMT | 11,295,304 | 2026-12-08T07:33:09Z | 593f4ff0c53ece2ed3008c651322b02101bc810704cd994d3da93b44f59a607b |
| morticd10_part2.zip | Wed, 02 Sep 2026 04:38:47 GMT | 10,645,249 | 2026-12-08T07:39:14Z | 89e84551bbe71c5a5c4d688b4cb5208e515de24ea4d188dad3543fb3e5f4c00e |
| morticd10_part3.zip | Wed, 02 Sep 2026 04:38:48 GMT | 11,595,974 | 2026-12-08T07:39:24Z | af2eb7589b4819265a59f727aad975a2b82ba5c9a208eaa74b59b2c42bb0d248 |
| morticd10_part4.zip | Wed, 02 Sep 2026 04:38:44 GMT | 8,956,670 | 2026-12-08T07:39:33Z | 2de453eb53c4c78276cb7a4f52b7165d056fdd7bb1cee4388c08b84dabffb04d |
| morticd10_part5.zip | Wed, 02 Sep 2026 04:38:42 GMT | 8,947,466 | 2026-12-08T07:39:40Z | 6baa52d694e95b1bc5c97c2905ea29e3502e43cc7e6bee8610e4c10862ac0d6f |
| morticd10_part6.zip | Wed, 02 Sep 2026 04:38:49 GMT | 6,825,637 | 2026-12-08T07:39:46Z | cfbb3374a460c71dfb943bef8556396335f5449eccf655adbb4575c5ee6b7197 |

- **HFA-MDB.** The stored answers record the version of WHO/Europe's API (5.0.0.75) and the date each measure was last updated, 2026-10-23 for all 15 (`derived/sources.csv`).
- **Life tables.** Every YLL answer records the SHA-256 of the file the server read: ce928a753647d82809fa85f3c3b52ab849b77dee5132414e5445f704de30d39c for WHO's methods paper (the GHE loss function) and 9ef33b6ecfb2827323441e4e47eaa5d7a5b377eb98967395260b7dc69777e2b6 for IHME's reference life table.
- **Version of the server.** No stored answer records the version of `who-europe-mcp`, although plan section 10 promised it. `pyproject.toml` pinned commit ec5949b of the server until commit e48ebc9 of this repository (2026-12-08, 10:22 UTC) and 27571d0 afterwards, and `uv.lock`, added on 2026-12-09, records the full hash of the second pin. By the retrieval times in the manifest the deaths, List 1 and SDR answers were stored before the change of pin and the YLL and nervous system answers after it. The version that was installed at each moment is recorded nowhere.
- **Order of the plan and the results.** The plan's commit is dated 07:31 UTC on 2026-12-08 and the first stored answer 07:39 UTC. The server's cache downloaded `morticd09.zip` at 07:20 UTC, before the plan's commit. The cache is shared with other uses of the server on the author's machine, and no record shows which calls were made in those minutes. The check that amendment 1 cites (the chapters of list 09N add up to all causes, and B47 equals B471 plus S479) used calls that were not stored. The commits of amendments 5 and 6 precede the commits of their results by about two and three minutes, and several commits share one timestamp. The history therefore agrees with the order the plan states and cannot prove it.
- **GBD files.** They are outside the repository. `docs/gbd-request.md` gives the request settings and the checksums of the copies used.

## Population

`wpp/` holds the UN World Population Prospects 2024 subset used for population and estimated deaths (CC BY 3.0 IGO), with its source in `wpp/SOURCE.md`.

## Derived tables

`derived/` holds the tables that the write-up quotes, computed from the stored answers and the WPP subset. Tables whose name starts with `posthoc_` were added after results were known. The last group below was added on 2026-12-09 after the two reviews of the write-up, both made by an AI model (Claude) at the author's request (amendments 7 and 8), by `scripts/posthoc_tables.py` unless another script is named.

Tables of the registered analysis:

- `quality_by_year.csv` and `quality_by_window.csv` (from `scripts/quality.py`): registered deaths, WPP 2024 estimated deaths and their ratio (registration completeness), deaths and share with ill-defined causes, and deaths and share of unspecified age, for every country, year with data and sex, and for every window of `src/cayll/years.py` with the outcome of each rule of plan section 6. Window figures are ratios of sums over the years with data. Completeness here is measured against WPP's modelled deaths, which are themselves an estimate.
- `yll_who_ghe_by_year.csv` and `yll_who_ghe_by_window.csv` (from `scripts/yll_tables.py`): YLL with the WHO GHE loss function, YLL per death, crude and ESP 1976 age-standardised YLL rates per 100,000, each group's share of all-cause YLL and its rank, built from the 7,704 stored `compute_years_of_life_lost` answers under `raw/yll/who_ghe/`.
- `yll_gbd_by_year.csv` and `yll_gbd_by_window.csv`: the same YLL tables with the GBD 2023 reference life table, from 7,704 answers under `raw/yll/gbd/` (`scripts/pull_yll.py --gbd`). IHME's file stays outside the repository; the server read it through an environment variable.
- `sdr_ratios.csv` (from `scripts/sdr_ratios.py`, amendment 3): mean HFA-MDB SDR of each country, of the WHO European Region and of CARINFONET over each window, with the years each series has and the ratios of the country to each region.
- `gbd_comparison.csv` and `gbd_comparison_spearman.csv` (from `scripts/gbd_comparison.py`, amendment 5): registered-death YLL against GBD 2023 YLL for the compared groups, with ratios, shares, share differences, large-disagreement flags and the Spearman rank correlation per country and window. The lower and upper sums of GBD's intervals are indicative only, since GBD's intervals do not add across causes or years; a cause that is subtracted takes its upper bound off the lower sum.
- `section7_within.csv` and `section7_between.csv` (from `scripts/sections.py`, amendment 6): the change of each group between the early and the latest window per country and sex, and the latest-window rates across the countries with completeness of 0.80 or more, with every flag of amendment 6. The flag `unreliable_coding_change` covers eight of Kazakhstan's groups since amendment 7.
- `section9_<name>_within.csv`, `section9_<name>_between.csv`, `section9_differences.csv` and `section9_rank_correlations.csv`: the same comparisons for the three sensitivity analyses (`gbd_life_table`, `pre_pandemic`, `ill_defined_spread`) and what each changes against the main analysis; `yll_who_ghe_spread_by_window.csv` is the window table with ill-defined deaths spread over the disease groups. After the first run two counting rules were tightened, which changes no rate, share or rank of any group: a rate change that becomes zero (COVID-19 before the pandemic, or the emptied ill-defined group) no longer counts as a change of sign, and a country with no YLL for a group gets no rank between countries.
- `list1_ranking.csv` (plan section 4.2, tabulated on 2026-12-09): registered deaths by most specific List 1 category in each latest window and sex, with the ICD-10 codes each category was asked with, its share of registered deaths and its rank. The ranking is by deaths, since YLL were computed for the broad groups only. WHO's names of the categories are in Table 8 of the WHO Mortality Database documentation and are not copied here.
- `results_by_sex.csv` (plan section 5, collected on 2026-12-09): completeness, the all-cause age-standardised YLL rate, the ratio of men's rate to women's, YLL per death and the two largest cause groups (circulatory disease as one group) for men and for women in each window.
- `gbd_disagreement_counts.csv` (plan section 8, counted on 2026-12-09): the number of group comparisons with GBD that have a ratio, and how many are below 0.67 or above 1.5, per country and window and in total.

Tables added after results were known (post hoc):

- `posthoc_nervous_system.csv` (from `scripts/nervous_table.py`, amendment 4, added after the YLL were computed): deaths coded G00-G99, G93 and G31 beside the circulatory and residual groups, for every ICD-10 country-year and sex, from 627 answers stored under `raw/posthoc/nervous/` by `scripts/pull_nervous.py`.
- `posthoc_death_shares_by_year.csv`: registered deaths in each cause group, in the three circulatory groups together and in all causes, with each one's share of all registered deaths, per country and year, both sexes.
- `posthoc_kazakhstan_by_age.csv` (amendment 8): Kazakhstan's registered deaths below age 75 and from age 75, with the age groups 70-74 and 75-79 on their own, in 2008, 2012 and 2013, both sexes, for circulatory disease, ill-defined causes, respiratory diseases, digestive diseases, endocrine diseases (diabetes with the other endocrine group), the residual group and all causes. It shows at which ages each group's count moves at the two steps and cannot show which deaths moved.
- `posthoc_covid_codes.csv`: deaths under U07.1 and U07.2 beside deaths under B34.2 (coronavirus infection, unspecified site), per country and year from 2019, both sexes. The B34.2 count comes from the most frequent codes that a stored answer lists, at most 20 per answer; where the code is not listed, `coronavirus_code_at_most` gives the largest count it can have. Years with three-character codes have B34 only.
- `posthoc_sdr_all_cause_periods.csv`: the all-cause SDR ratio to the WHO European Region for 1991-1995, 2015-2019, 2020-2021, 2022 and the latest window of amendment 3, beside registration completeness for the same years.
- `posthoc_benchmarks.csv`: registration completeness and the ratio of registered-death YLL to GBD's YLL for all causes, per country and window over the same years, each checked against 0.80.
- `posthoc_between_sensitivity.csv`: the between-country comparison on the latest windows and on the same years (2011-2015), each with the rate as computed and with the rate divided by completeness, both sexes.
- `posthoc_shares_circulatory_combined.csv` and `posthoc_circulatory_combined_change.csv`: shares of YLL and ranks with the three circulatory groups joined, and the change between the windows of the circulatory groups taken together.
- `posthoc_uzbekistan_i11.csv`: hypertensive heart disease (I11) among Uzbekistan's other circulatory deaths in every ICD-10 year.

Records:

- `amendment11_changes.csv` (from `scripts/amendment11_changes.py`, amendment 11): every YLL call whose arguments amendment 11 changed, with the SHA-256 of its arguments before and after, and every value of the YLL tables, of the between-country tables and of the ranks that the correction changed, with its value before and after. The script compares the manifest and the derived tables with those of the commit of amendment 11, so it needs the git history of the repository. The stored answers that the correction replaced are kept on the author's machine outside `raw/`.
- `sources.csv`: what the stored answers record about WHO's raw files, the HFA-MDB measures and the two life tables, with the number of answers that name each one.
- `standard_population_check.csv` (from `scripts/check_standard_population.py`): how far WHO/Europe's all-cause SDR lies from a recomputation with each European standard population.

The tables hold counts, rates and ratios. `gbd_comparison.csv` holds sums of GBD's YLL by group, and it, `gbd_comparison_spearman.csv`, `gbd_disagreement_counts.csv`, `posthoc_benchmarks.csv`, the `yll_gbd_*` tables and the `section9_gbd_life_table_*` tables are derived from IHME data. Any publication of them carries the line "Source: Institute for Health Metrics and Evaluation. Used with permission. All rights reserved."

## Figures

`figures/fig1_completeness.png` to `figures/fig6_gbd_ratio.png` are drawn by `scripts/figures.py` from the tables above only. Each figure names its data source and its table in the footer, and the GBD figure carries IHME's source line.
