# Analysis plan: years of life lost by cause in Central Asia

Written on 2026-12-08, before any number for this analysis was computed. This file is the first commit of the repository, so its date can be checked. Any later change to the plan is added as a dated amendment at the end of this file; the text above the amendments is not edited.

Author: Damir Iskakov. The analysis uses `who-europe-mcp` (https://github.com/IskakovDamir/who-europe-mcp), an MCP server built for this project, for every death count, every years-of-life-lost (YLL) calculation and every WHO/Europe indicator.

## 1. Question

Which causes of death cost Kazakhstan, Kyrgyzstan, Tajikistan, Turkmenistan and Uzbekistan the most years of life; how has this changed since the early 1990s; how do the five countries compare with the WHO European Region; and where are the registered data too thin to say.

A second question, answered in its own section: how do YLL computed from registered deaths compare with the YLL that the Global Burden of Disease study (GBD) models for the same countries, causes and years.

## 2. Data sources

| Source | What it gives | Access | Terms |
|---|---|---|---|
| WHO Mortality Database, raw files (WHO) | Registered deaths by cause, sex and age group per country and year | `who-europe-mcp`: `get_deaths_by_age`, `compute_years_of_life_lost` | Acknowledge WHO, credit the analysis to its author, no commercial use, refer anyone who wants the files to WHO |
| WHO/Europe European mortality database (HFA-MDB) | Age-standardised death rates (SDR) by cause for each country and for the WHO European Region | `who-europe-mcp`: `get_measure_data` | CC BY-NC-SA 3.0 IGO |
| UN World Population Prospects 2024 (UN DESA Population Division) | Population by sex and five-year age group (1 July), and estimated deaths by sex and age, for every year | CSV files from https://population.un.org/wpp/ | CC BY 3.0 IGO |
| WHO Global Health Estimates standard loss function | Remaining life expectancy by age used to value each death (main analysis) | Table 2.1 of WHO/HSD/DDA/GHE/2026.3, read by `who-europe-mcp` | Read on the user's machine, values not redistributed |
| GBD 2023 reference life table (IHME) | Remaining life expectancy by age (sensitivity analysis and GBD comparison) | CSV downloaded by Damir from the GHDx record "GBD 2023 Demographics 1950-2023" | IHME user agreement, no redistribution |
| GBD 2023 results (IHME) | Modelled YLL by cause, country, sex and year | GBD Results Tool export by Damir | IHME user agreement, no redistribution |

WPP 2024 values for 2024 are projections (medium variant). They are used only where a window includes 2024, and the write-up says so.

## 3. Countries, years and periods

The WHO Mortality Database holds these years for the national level (WHO availability file of 20 February 2026):

| Country | ICD-9 years (list) | ICD-10 years (list) |
|---|---|---|
| Kazakhstan | 1981-1982, 1985-1990 (09N), 1991-2003 (09B) | 2004-2012 (101), 2013-2015 and 2017 (103), 2016 and 2018-2024 (104) |
| Kyrgyzstan | 1981-1982, 1985-1999 (09N) | 2000-2023 (104) |
| Tajikistan | 1981-1982, 1985-2005 (09N) | 2016-2022 (103) |
| Turkmenistan | 1981-1982, 1985-1990 (09N), 1991-1993 (09B), 1994-1998 (09N) | 1999-2015 (101) |
| Uzbekistan | 1981-1982, 1985-2003 (09N) | 2004-2005 and 2009-2019 (103), 2020-2024 (104) |

Two five-year windows are compared for each country, with deaths and population summed over the years of a window:

- early window: 1991-1995 for all five countries;
- latest window: the last five years with data, which are 2020-2024 for Kazakhstan and Uzbekistan, 2019-2023 for Kyrgyzstan, 2018-2022 for Tajikistan and 2011-2015 for Turkmenistan.

Annual series by broad cause group are also shown for every year with data from 1991 on, as context for the two windows.

The latest windows of four countries include the COVID-19 pandemic. COVID-19 is its own cause group, and a pre-pandemic window (2015-2019; 2016-2019 for Tajikistan, which has no 2015 data) is reported as a sensitivity analysis. Turkmenistan's latest window ends in 2015 and needs no such check. Turkmenistan has no data after 2015, so its latest window is ten years older than the others; every comparison involving it says so.

## 4. Cause groups

### 4.1 Broad groups (both windows, all countries)

The broad groups can be built in ICD-9 and ICD-10 alike. ICD-9 years use the Basic Tabulation List (09B) or the special list reported by former USSR countries (09N), which uses the same BTL items with additional detailed items (WHO Mortality Database documentation, Table 6), so the BTL chapters below apply to both. Whether a file reports chapter totals next to their detailed items, or only the detailed items, is checked before summing, so no death is counted twice.

| Group | ICD-10 | ICD-9 BTL | ICD-10 Mortality Tabulation List 1 (101) |
|---|---|---|---|
| Infectious and parasitic diseases | A00-B99 | B01-B07 | 1001 |
| Neoplasms | C00-D48 | B08-B17 | 1026 |
| Diabetes mellitus | E10-E14 | B181 | 1052 |
| Other endocrine, nutritional and metabolic diseases | E00-E07, E15-E88 | B18 except B181, B19 | 1051 minus 1052 |
| Ischaemic heart disease | I20-I25 | B27 | 1067 |
| Cerebrovascular disease | I60-I69 | B29 | 1069 |
| Other circulatory diseases | I00-I19, I26-I59, I70-I99 | B25, B26, B28, B30 | 1064 minus 1067 and 1069 |
| Respiratory diseases | J00-J98 | B31, B32 | 1072 |
| Digestive diseases | K00-K92 | B33, B34 | 1078 |
| Maternal conditions | O00-O99 | B38-B41 | 1087 |
| Perinatal conditions | P00-P96 | B45 | 1092 |
| Congenital anomalies | Q00-Q99 | B44 | 1093 |
| Ill-defined causes | R00-R99 | B46 | 1094 |
| Transport injuries | V01-V99 | B47 | 1096 |
| Suicide | X60-X84 | B54 | 1101 |
| Homicide | X85-Y09 | B55 | 1102 |
| Other external causes | V01-Y89 except the three above | B48-B53, B56 | 1095 minus 1096, 1101 and 1102 |
| COVID-19 | U07.1, U07.2 | none | 1903 |
| All other diseases | every remaining code | every remaining item | every remaining code |

The groups add up to all causes. The ICD-9 and ICD-10 boundaries of a group are close but not identical; the write-up states this and does not read small changes in a group across the ICD-9 to ICD-10 switch as real.

### 4.2 Detailed causes (latest window)

The categories of the ICD-10 Mortality Tabulation List 1 are the detailed level for all five countries in the latest window: Turkmenistan reports in this list, and the other four report three- or four-character ICD-10 codes that `who-europe-mcp` aggregates into the list's categories using the ICD-10 ranges in the WHO Mortality Database documentation (Table 8). Only the most specific categories are ranked (for example 1029, stomach cancer, and not 1026, all neoplasms).

## 5. Measures

- YLL for each group, country, sex, window and year: deaths in each age group times the standard remaining life expectancy for that age, undiscounted and not age-weighted, computed by `compute_years_of_life_lost`. The main analysis uses the WHO GHE standard loss function. Deaths of unspecified age are spread over the age groups in proportion to deaths of known age, and their share is reported.
- Crude YLL rate per 100,000: YLL divided by the WPP 2024 population of the same country, sex and years.
- Age-standardised YLL rate per 100,000: direct standardisation of age-specific YLL rates to the European standard population used by WHO/Europe for its SDRs, so that our rates and WHO/Europe's SDRs share one standard. The source of the standard's values is recorded in the code.
- Share of a country-window's YLL taken by each group, and the rank of each group by YLL.
- YLL per death for each group.

All measures are reported for both sexes combined, and for men and women separately.

## 6. Completeness rules

These rules are applied to every country-window before results are read, and the write-up reports them as findings in their own right.

1. Registration completeness: registered all-cause deaths divided by WPP 2024 estimated deaths for the same country, sex and years. High is 0.90 or more, moderate 0.80 to 0.90, low below 0.80. For a low window, cause shares and ranks are reported with a caveat, and its YLL rates are shown but not used to compare levels with other countries or windows.
2. Ill-defined causes: the share of deaths in R00-R99 (B46 in ICD-9, 1094 in list 101). Below 0.10 is acceptable, 0.10 to 0.20 is reported with a caveat, and at 0.20 or more the detailed ranking of section 4.2 is not reported for that window (broad groups only).
3. Years present: a window counts only if at least three of its five years have data. All windows in section 3 meet this rule.
4. Deaths of unspecified age: a share above 0.05 in a window is reported as a caveat.
5. A finding about a cause is phrased as being about registered deaths. Where rules 1 or 2 flag a window, the write-up says what the data cannot show.

## 7. Comparisons

1. Within each country, between the two windows: change in the age-standardised YLL rate and in the share and rank of each broad group.
2. Between the five countries, in the latest window: age-standardised YLL rates by broad group, for windows with registration completeness of 0.80 or more.
3. With the WHO European Region: WHO/Europe's own SDRs from HFA-MDB, both sexes, for each country, for the WHO European Region (`WHO_EURO`) and for its Central Asian group (`CARINFONET`). The ratio of each country's SDR to the regional SDR is reported for the mean over 1991-1995 and for the mean over the last five years that HFA-MDB has for each country (the years used are stated). Measures: all causes (HFAMDB_113), circulatory diseases (275), ischaemic heart disease (437), cerebrovascular diseases (146), malignant neoplasms (634), respiratory diseases (307), digestive diseases (291), chronic liver disease and cirrhosis (159), infectious and parasitic diseases (404), diabetes mellitus (199), external causes (377), transport accidents (798), suicide (771), homicide (388) and ill-defined causes (782). These SDRs rest on the same registered deaths and inherit WHO/Europe's caveat on under-registration in Central Asia.
4. With GBD 2023 (section 8).

No significance tests are made on changes over time; the analysis is descriptive. It makes no causal claims and no forecasts, and it does not impute missing years.

## 8. Comparison with GBD 2023

For this section our YLL are recomputed with the GBD 2023 reference life table, so that both sides value a death the same way. GBD YLL (number and age-standardised rate, both sexes, all ages) are mapped to the broad groups of section 4.1 through GBD's cause hierarchy; groups that cannot be matched one to one are reported as not compared. For each country, window and group:

- the ratio of registered-death YLL to GBD YLL;
- the difference in each group's share of all YLL;
- the Spearman rank correlation between the two rankings of the broad groups.

A ratio below 0.67 or above 1.5 is reported as a large disagreement. GBD adjusts for incomplete registration and reassigns ill-defined and other unusable codes, so disagreement is expected; the section reports where and how large it is, and does not decide which source is right.

## 9. Sensitivity analyses

1. GBD 2023 reference life table in place of the WHO GHE standard loss function for the main tables.
2. Pre-pandemic window (section 3) in place of the latest window.
3. Ill-defined deaths spread over the other disease groups in proportion to their deaths, in place of being kept as their own group.

## 10. Reproducibility and records

- Every call to `who-europe-mcp` is made by scripts in this repository, and each result is stored with its request, retrieval date and the `source` block the server returns (file names, WHO Last-Modified dates and SHA-256 of the raw files).
- Raw query results from the WHO Mortality Database and from GBD stay out of the public repository because of their terms; the repository holds a manifest with the SHA-256 and retrieval date of each stored result, and the derived tables (YLL, rates, shares, ratios) that the write-up uses. Anyone can rebuild the raw results by running the scripts, which download the files from WHO.
- WPP 2024 subsets may be stored in the repository with attribution under CC BY 3.0 IGO.
- Every number in the write-up traces to a derived table in the repository and from there to a stored query result.
- Versions of `who-europe-mcp` and of every source file are recorded with each run.

## 11. Output

A reproducible script or notebook, a few figures, and a short write-up in English for Damir's site. Whether the result is strong enough for a preprint is decided with Damir after the write-up exists.

## Amendments

### Amendment 1 (2026-12-08, before any YLL, rate or share was computed)

These make section 4.1 precise for the cause lists in the data; they change no question, window, measure or rule.

1. In list 09N the broad groups are built from its chapter codes CH01 to CH17, which stand for the BTL chapter ranges of section 4.1 (WHO Mortality Database documentation, Table 6), and from the BTL items B181, B27, B29, B47, B54 and B55 for the specific groups. For every 09N country-year of the five countries, the chapters add up to all causes, and those items lie inside their chapters; B47 equals B471 plus S479, so it holds all transport injuries.
2. In years reported with three-character ICD-10 codes (list 103), COVID-19 is U07, which also holds U07.0 (vaping-related disorder); years with list 104 use U07.1-U07.2.
3. The respiratory group follows the Mortality Tabulation List 1 range J00-J98, so J99 falls under all other diseases; the digestive group is K00-K92.
4. "All other diseases" is computed as all causes minus every other group, so the groups add up to all causes by construction. `scripts/check_groups.py` checks that no group is negative in any age group.

### Amendment 2 (2026-12-08, before any YLL, rate or share was computed)

This makes section 4.2 precise; it changes no question, window, measure or rule.

1. Table 8 of the WHO Mortality Database documentation leaves some codes of an aggregate outside all of its subcategories: 1057 is printed as F20-F99, so the dementias and other codes in F01-F09 sit only in 1055, and 1073 is J10-J11, so J09 sits only in 1072; smaller gaps exist under 1001, 1026, 1051, 1058, 1064, 1078, 1084 and 1087. Each such aggregate gets one extra category for its remaining codes, so that no registered death drops out of the detailed ranking. In list 101 (Turkmenistan) the extra category is the aggregate minus its subcategories.
2. In years reported with three-character codes (list 103), category 1903 (COVID-19) is U07, and category 1902 (U07.0, vaping-related disorder) cannot be separated and is not ranked.

### Amendment 3 (2026-12-08, before any SDR mean or ratio was computed)

This changes the latest window of section 7, item 3, for Tajikistan, and makes the item precise where HFA-MDB has gaps. The SDRs had been downloaded at this point, and the all-cause values had been used only to check which European standard population WHO/Europe uses (`scripts/check_standard_population.py`).

1. On 2026-12-08 HFA-MDB has Tajikistan for 1985-2005 and 2016-2017 only. Read literally, "the last five years that HFA-MDB has" would join 2003-2005 to 2016-2017. Decided with Damir: Tajikistan's latest window in this comparison is 2016-2017, and the write-up flags that it has two years, which is fewer than rule 3 of section 6 asks for. The latest windows that follow from the rule for the other countries are Kazakhstan and Kyrgyzstan 2018-2022, Turkmenistan 2009-2013 and Uzbekistan 2015-2019.
2. For every country, the regional means (WHO_EURO and CARINFONET) are taken over the same calendar years as the country's mean, so that each ratio compares the same years.
3. Each window is fixed by the all-cause measure (HFAMDB_113) and used for every measure. Where a series lacks some years of a window, its mean is taken over the years it has and those years are listed: for example CARINFONET stops in 2019, so its latest-window means for Kazakhstan and Kyrgyzstan rest on 2018-2019. Where the country or the regional series has no year in the window, that ratio is not reported; on 2026-12-08 this applies to chronic liver disease and cirrhosis (HFAMDB_159) for Turkmenistan's latest window, which HFA-MDB has only up to 1998.

### Amendment 4 (2026-12-08, post hoc: added after the YLL with the WHO GHE loss function were computed)

This adds a descriptive check and changes no group, measure, window or rule. It is reported in the write-up as found after the results, not as part of the registered plan.

1. What prompted it. In Kazakhstan the residual group "all other diseases" ranks first by YLL in the latest window (17 % of YLL, both sexes), against 3.4 % to 7.5 % in every window of the other four countries. Its share of registered deaths grows from 2.3 % in 2008 to 24.9 % in 2024 while the three circulatory groups fall.
2. The check, decided with Damir. For every country, ICD-10 year and sex, `scripts/pull_nervous.py` stores the deaths coded G00-G99 (diseases of the nervous system) and, in years with detailed codes (lists 103 and 104), G93 (other disorders of brain) and G31 (other degenerative diseases of nervous system); list 101 cannot isolate G93 or G31. `scripts/nervous_table.py` sets them beside the circulatory and residual groups in `data/derived/posthoc_nervous_system.csv`.
3. What it shows (both sexes). In Kazakhstan G00-G99 holds 0.9 % to 1.2 % of registered deaths in 2004-2010 and 19.1 % in 2024, G93 alone rises from 1.6 % in 2013 to 14.1 % in 2024, and the circulatory groups fall from 51.1 % in 2004 to 22.2 % in 2024. In the other four countries G00-G99 stays between 1.0 % and 3.5 % of deaths in every ICD-10 year except Uzbekistan in 2022 (5.0 %).
4. How it is used. The cause groups stay as registered and no deaths are moved between groups, because the data do not say where these deaths belong. The write-up reports the shift in its data quality section, says that it points to a change in how deaths are coded in Kazakhstan, and treats Kazakhstan's change in the circulatory groups and in the residual group between windows as unreliable.

### Amendment 5 (2026-12-08, before any comparison with GBD was computed)

This makes section 8 precise. The GBD 2023 Results exports (YLL, both sexes, 1991-1995 and 2011-2023) and our YLL with the GBD 2023 reference life table had been produced at this point, and no ratio, share difference or rank correlation between them had been computed.

1. Mapping. Each broad group is compared with one GBD cause, or with a GBD cause minus named children, or with a sum of GBD causes whose ICD-10 content matches the group:
   - neoplasms: Neoplasms;
   - diabetes: Diabetes mellitus;
   - ischaemic heart disease: Ischemic heart disease;
   - cerebrovascular disease: Stroke;
   - other circulatory diseases: Cardiovascular diseases minus Ischemic heart disease and Stroke;
   - respiratory diseases: Lower respiratory infections plus Upper respiratory infections plus Chronic respiratory diseases;
   - digestive diseases: Digestive diseases;
   - maternal conditions: Maternal disorders;
   - perinatal conditions: Neonatal disorders;
   - congenital anomalies: Congenital birth defects;
   - transport injuries: Transport injuries;
   - suicide: Self-harm;
   - homicide: Interpersonal violence;
   - COVID-19: COVID-19.
   Not compared: infectious and parasitic diseases (GBD spreads A00-B99 over several branches and adds codes outside A00-B99, such as meningitis), other endocrine, nutritional and metabolic diseases (spread over several GBD branches), ill-defined causes (GBD reassigns them), other external causes (they include events of undetermined intent, which GBD reassigns) and all other diseases (a residual). All causes are compared as a whole.
2. Measure. Ratios and shares use YLL numbers, because GBD's age-standardised rates use GBD's own standard population and ours use ESP 1976. Both sexes only, since the exports hold both sexes only.
3. Years. GBD years are summed over the years of each window that both sources have: 1991-1995 for the early window, and for the latest window Kazakhstan and Uzbekistan 2020-2023 (the exports end in 2023), Kyrgyzstan 2019-2023, Tajikistan 2018-2022 and Turkmenistan 2011-2015. Our YLL are summed over the same years.
4. The Spearman rank correlation is taken over the compared groups only, ranked by YLL number in each source.

### Amendment 6 (2026-12-08, before the comparisons of section 7 and the sensitivity analyses of section 9 were computed)

This makes sections 7 and 9 precise. At this point the window tables of YLL (`data/derived/yll_*_by_window.csv`) had been computed, and the all-cause age-standardised YLL rate, the all-cause YLL per death and the four largest groups by share of YLL had been printed for each country and window (both sexes) as a check; no change between windows and no comparison between countries had been computed.

1. Section 7, item 1 (within each country, early against latest window, for each sex): the change in each group's age-standardised YLL rate (latest minus early, and latest divided by early), and the change in its share of YLL and in its rank. Following rule 1 of section 6, the rate change is marked as not usable when either window has registration completeness below 0.80 for that sex; shares and ranks are always reported, with the completeness and ill-defined classes of both windows beside them. Following amendment 4, Kazakhstan's changes in the three circulatory groups and in all other diseases are marked as unreliable. Every early window uses ICD-9 and every latest window ICD-10, so every change crosses the revision; the write-up says so and does not read small changes as real.
2. Section 7, item 2 (between countries, latest window, for each sex): each group's age-standardised YLL rate in the countries whose latest window has registration completeness of 0.80 or more for that sex, and the rank of each such country for that group.
3. Section 9, item 3 (ill-defined deaths spread): within each country, year, sex and age group, the deaths and YLL of the ill-defined group are moved to the disease groups in proportion to their deaths in that age group. The disease groups are all groups except ill-defined causes and the four injury groups (transport, suicide, homicide, other external causes); COVID-19 and all other diseases count as disease groups. Within a country, year and sex every group has the same age groups (checked for all 145 country-years, both sexes), so this is exact apart from the neonatal and postneonatal split of age 0.
4. Section 9, item 2 (pre-pandemic window): the pre-pandemic windows of section 3 replace the latest windows; Turkmenistan has none, because its latest window (2011-2015) already precedes the pandemic, so its latest window stays.
5. Each sensitivity analysis re-runs items 1 and 2 above and is reported by what differs from the main analysis: the Spearman correlation between the main and the sensitivity ranking of the groups in each country, window and sex, every group whose rank changes, every usable rate change whose sign changes, and every country whose rank for a group changes in the between-country comparison.

### Amendment 7 (2026-12-09), after an independent review of the write-up

An independent reviewer read the published write-up (commit 83dd43f), confirmed that every table regenerates from the stored answers, and found that several conclusions went further than the data. This amendment records what changes in response. Everything in it was decided after the results were known, and after the reviewer's figures had been recomputed from the stored answers, so every item is post hoc; items 8a to 8c carry out analyses that the plan had registered and the first write-up left out. The text above this amendment is not edited. No new call to `who-europe-mcp` was made for this revision: every new table is built from the stored answers and from tables already in `data/derived/`, by `scripts/posthoc_tables.py` and, for one table, by `scripts/check_standard_population.py`.

1. Kazakhstan's fall in circulatory deaths has two phases, and the first one is a rise in ill-defined causes. Amendment 4 set the fall of the circulatory groups beside the rise of nervous system codes. The yearly shares of registered deaths (`posthoc_death_shares_by_year.csv`, both sexes) show that the timing does not match. The circulatory share falls from 50.3 % in 2008 to 30.2 % in 2012, which is 20.1 of the 28.9 points lost between 2004 and 2024; over those four years nervous system codes rise from 0.9 % to 2.9 % and ill-defined causes from 5.5 % to 22.2 %. Between 2012 and 2013, when Kazakhstan's data change from list 101 to three-character codes, ill-defined causes drop to 6.6 % and respiratory diseases (6.7 % to 11.8 %), digestive diseases (6.9 % to 10.0 %), diabetes (0.8 % to 1.5 %) and the residual group (4.6 % to 10.5 %) step up, while the circulatory share stays at about 30 %. From 2013 to 2024 the circulatory share falls by a further 8.4 points while G93 rises from 1.6 % to 14.1 %. The write-up describes these two phases, figure 3 shows ill-defined causes, and the wording that paired the circulatory fall with the G93 rise as simultaneous is removed. The flag `unreliable_coding_change` of amendment 6 (`src/cayll/compare.py`) is extended from the three circulatory groups and the residual group to Kazakhstan's ill-defined causes, respiratory diseases, digestive diseases and diabetes, because each of them changes level at the 2012 to 2013 change of cause list and a change between the windows can therefore come from the list. The data do not say why either shift happened, and no deaths are moved between groups.
2. COVID-19 deaths coded outside the COVID-19 group. Plan section 4.1 and amendment 1 define the COVID-19 group as U07.1 and U07.2 (U07 in three-character years), and that definition stays. `posthoc_covid_codes.csv` sets beside it the deaths coded B34.2 (coronavirus infection, unspecified site), which fall in the infectious and parasitic group. Uzbekistan has no death under U07.1 or U07.2 in 2020-2024 and 5,814, 3,866, 806, 104 and 9 deaths under B34.2 in those five years; Kazakhstan has 1,535 under B34.2 in 2020 beside 3,194 under U07.1 and U07.2. The counts come from the most frequent codes that the stored answers list (at most 20 per answer), so a code that is absent from a list has an upper bound and no exact count. The cause groups stay as registered, because the stored answers do not hold B34.2 deaths by age. Every sentence of the write-up about COVID-19 codes and about infectious diseases in 2020-2024 is reworded accordingly.
3. Regional comparison (section 7, item 3). `posthoc_sdr_all_cause_periods.csv` gives the all-cause SDR ratio to the WHO European Region for 1991-1995, for the pre-pandemic years 2015-2019, for 2020-2021 and for 2022, beside the latest window of amendment 3 and beside registration completeness for the same years. The write-up reports the pre-pandemic ratio next to the latest one, because the latest windows of Kazakhstan and Kyrgyzstan (2018-2022) rest on the two pandemic years, and it carries WHO/Europe's caveat on under-registration that section 7, item 3 promised and the first write-up omitted. Tajikistan is left out of every statement that the gap to the region grew: its ratio rose by a factor of 1.17 between 1991-1995 and 2016-2017 while its completeness rose by a factor of 1.145.
4. Two benchmarks for missing deaths. `posthoc_benchmarks.csv` sets registration completeness (registered deaths divided by UN-estimated deaths) beside the ratio of registered-death YLL to GBD's YLL for all causes, per country and window over the same years, and checks both against the 0.80 threshold that rule 1 of section 6 fixed for the first only. The write-up says where they disagree (Kyrgyzstan's and Uzbekistan's latest windows) and which rate comparisons hold under either.
5. Sensitivity of the between-country comparison (section 7, item 2). `posthoc_between_sensitivity.csv` repeats the comparison with every country on the same years, 2011-2015 (Turkmenistan's latest window; Tajikistan has no data for these years), and with each age-standardised YLL rate divided by registration completeness, which assumes that unregistered deaths have the ages and causes of registered ones. A ranking between countries stays in the write-up only if it is the same in all four versions (latest windows and same years, each with and without the division).
6. Circulatory disease as one group. `posthoc_shares_circulatory_combined.csv` ranks the cause groups with ischaemic heart disease, cerebrovascular disease and other circulatory diseases joined. The write-up gives this ranking first and the ranking of the 19 groups second, and the caption of figure 4 says which groups the figure joins.
7. Changes that may be coding or definition shifts are no longer read as real change. `posthoc_circulatory_combined_change.csv` gives the change of the circulatory groups taken together (in Uzbekistan the fall of ischaemic heart disease and the rise of other circulatory diseases nearly cancel). Kazakhstan's rises in diabetes and digestive diseases are flagged under item 1. The rise of registered perinatal deaths (Kazakhstan 2007 to 2008, Kyrgyzstan 2003 to 2004, Turkmenistan 2006 to 2015, and Uzbekistan 2013 to 2015, which was noticed while the others were checked) is reported with the dates on which Kazakhstan's and Kyrgyzstan's statistical offices say they adopted WHO's live birth criteria; no such source was found for Turkmenistan or Uzbekistan, so those cases are worded as a possibility. Tajikistan's fall in YLL per death is reported without being read as ageing, since both of its windows have low completeness.
8. Registered analyses that the first write-up left out.
   a. Detailed ranking (section 4.2). The List 1 answers had been pulled and not tabulated. `list1_ranking.csv` ranks the most specific List 1 categories of each latest window by registered deaths. Sections 4.2 and 5 intended a ranking by YLL. YLL were computed through the server for the broad groups only, and this revision makes no new server call, so the YLL ranking of detailed causes remains undone.
   b. Results by sex (section 5). The derived tables already held men and women; `results_by_sex.csv` collects the main measures for each sex and the write-up reports them. Turkmenistan's latest window has completeness of 0.79 for women, below the 0.80 of rule 1, so its rates for women are not used to compare levels.
   c. Count of large disagreements with GBD (section 8). `gbd_disagreement_counts.csv` counts the group comparisons with a ratio below 0.67 or above 1.5: 49 of 134.
9. Claims in the text. The first write-up said that every number came from the tables while about twenty counts, ranks and years had been typed by hand. `scripts/render_writeup.py` now checks two more things: a list of claims, each tied to the phrase that states it and tested against the tables, and that no number is typed into a template outside a short list of allowed forms (years that label a value, constants of the plan, codes of classifications, references to the plan, dates, and figures from cited papers). `posthoc_uzbekistan_i11.csv` and `standard_population_check.csv` hold two numbers that had no table.
10. Corrections of wording and of one table. Section 3 says that Turkmenistan's latest window is ten years older than the others; its last year, 2015, is seven years before Tajikistan's (2022), eight before Kyrgyzstan's (2023) and nine before Kazakhstan's and Uzbekistan's (2024), and the write-up now says so. The lowest Spearman correlation with GBD, 0.67, is stated as a number. The years without data (Tajikistan 2006-2015, Uzbekistan 2006-2008) are named in the write-up. In `gbd_comparison.csv` the indicative lower sum of GBD's interval exceeded the upper sum for other circulatory diseases in seven rows, because the bounds of the two subtracted causes were subtracted from the bound of the same side; a subtracted cause now widens the interval. No ratio or share changes.
11. Reproduction. The GBD steps are optional: without IHME's files `scripts/sections.py` skips the life table sensitivity analysis and leaves its tables untouched. `docs/gbd-request.md` holds the settings of the two GBD Results requests and of the life table download, which had been recorded outside the repository, and the code no longer names a request. The write-up lists every step in order.
12. What the records do and do not show (section 10). The manifest's SHA-256 covers each stored answer as written, with its retrieval times, so a new pull gives other hashes even for identical data. The stored answers record the name, Last-Modified date, size and ETag of each WHO raw file, and no checksum of it; `data/README.md` adds SHA-256 values computed on 2026-12-09 from the copies in the server's cache. No answer records the version of `who-europe-mcp`. `pyproject.toml` pinned commit ec5949b until commit e48ebc9 of this repository (10:22 UTC on 2026-12-08) and 27571d0 after it. By the retrieval times in the manifest, the deaths, List 1 and SDR answers were stored before that change and the YLL and nervous system answers after it, and the version that was installed at each moment is recorded nowhere. The check that amendment 1 cites (the chapters of list 09N add up to all causes, and B47 equals B471 plus S479) used calls that were not stored. The commits of amendments 5 and 6 precede the commits of their results by about two and three minutes, and several commits share one timestamp, so the commit history alone cannot show that those rules were fixed before the results were seen. The server's cache downloaded WHO's ICD-9 file at 07:20 UTC on 2026-12-08, eleven minutes before the commit of this plan; the cache is shared with other uses of the server on the author's machine, and no record shows which calls were made in those minutes.
13. What the manifest discloses. `data/manifest.csv` has a column `arguments`. For the 15,408 calls of `compute_years_of_life_lost` it holds the registered deaths by age that were passed to the tool, for every cause group, country, year and sex. Section 10 says that raw query results stay out of the repository; these deaths by age are derived from them and are in the repository's history since 2026-12-08. `data/README.md` and the write-up now describe the column as it is. Whether to keep it is left to the author; this revision neither removes the column nor rewrites history.

### Amendment 8 (2026-12-09), after a second review of the revised write-up

The write-up as revised under amendment 7 was reviewed a second time. Both reviews, the one that amendment 7 records and this one, were made at the author's request by an AI model (Claude) run as a separate reviewer, which was given the repository and not the reasoning behind the write-up. No human expert has reviewed the write-up yet. The second review reported that it had checked 136 numbers of the text against the tables and found no numeric error, and that several sentences claimed more than the tables support. This amendment records what changes in response. Every figure of the review was recomputed from the stored answers and the derived tables before it was used. Everything here was decided after the results were known, so every item is post hoc. The text above this amendment is not edited, the stored answers are unchanged, and no new call to `who-europe-mcp` was made: the one new table is built from the stored answers by `scripts/posthoc_tables.py`.

1. Gap to the WHO European Region (section 7, item 3, and amendment 7, item 3). The write-up said that the gap was wider before the pandemic than in 1991-1995 in Kazakhstan, Kyrgyzstan and Uzbekistan, and it left Tajikistan out because its completeness had risen by nearly as much as its ratio. Kazakhstan fails the same test: its ratio rises from 1.325 to 1.457, a factor of 1.100, while its completeness rises from 0.9014 to 0.9885, a factor of 1.097, so the ratio divided by completeness is 1.47 in both periods. In Kyrgyzstan (0.82 to 0.78) and Uzbekistan (0.87 to 0.82) completeness fell while the ratio rose. The write-up now says that the ratio was higher in the three countries, that the gap widened in Kyrgyzstan and Uzbekistan, and that nothing is concluded about the gap of Kazakhstan or of Tajikistan. The tested claim requires that the ratio grew by more than completeness and that completeness fell.
2. Between-country comparison (section 7, item 2, and amendment 7, item 5). The first revision said that Turkmenistan's lead came from comparing different periods, and it did not mention Kyrgyzstan. In `posthoc_between_sensitivity.csv` Turkmenistan is first in three of the four versions. In the fourth, the same years as registered, Kazakhstan stands at 30,122 and Turkmenistan at 29,686, a difference of 1.5 %; after the division by completeness Turkmenistan leads on the same years as well (35,198 against 30,523). The other reversal among the three countries is in the latest windows after the division, where Uzbekistan (26,756) passes Kazakhstan (26,331) by 1.6 %. Kyrgyzstan meets rule 1 of section 6 on 2011-2015 (completeness 0.83): its rate is 29,001 as registered, third of four, and 35,088 after the division, second. The write-up now shows the four versions in a table with Kyrgyzstan, says this, and gives no single ranking. Its statement on transport injuries is limited to Kazakhstan, Turkmenistan and Uzbekistan, because Kyrgyzstan's rate on 2011-2015 (923) is above Kazakhstan's (916). The test of every between-country statement now covers each country that meets the rule in the version tested.
3. Uzbekistan's COVID-19 codes (amendment 7, item 2). The sentence that Uzbekistan registered its COVID-19 deaths outside the COVID-19 codes stated an inference as a fact. `posthoc_covid_codes.csv` shows no death under U07.1 or U07.2, 10,599 deaths under B34.2 in 2020-2024, and at most 6 under all of B34 in 2019. Registered deaths from all causes rose by 37,084 from 2019 to 2020, and B34.2 holds 5,814 of them. The write-up now states the two observations, says that they point to COVID-19 deaths coded under B34.2, and says that the counts show where some COVID-19 deaths were coded and are no estimate of their number.
4. Citation of Akhmedullin and colleagues. The write-up attached the authors' sentence on coding drift to the fall of the cerebrovascular share of cardiovascular deaths. In the paper the sentence refers to the fall in cardiovascular mortality that the authors find for 2022, and the two shares (40.39 % in 2014 and 33.38 % in 2022) are given as supporting detail. The passage was read again on 2026-12-09 in the full text of the article at Europe PMC (PMC13822196), and both texts were corrected. The reference itself was right.
5. Kazakhstan's two steps (amendment 4 and amendment 7, item 1).
   a. The write-up said as a fact that the shifts move deaths between cause groups. It now describes two abrupt shifts in the shares of the cause groups and presents a change in certification or coding as its reading of them.
   b. `posthoc_kazakhstan_by_age.csv` is new. It gives the registered deaths below age 75 and from age 75, with the age groups 70-74 and 75-79 on their own, in 2008, 2012 and 2013, both sexes, for circulatory disease, ill-defined causes, respiratory diseases, digestive diseases, endocrine diseases (diabetes with the other endocrine group), the residual group and all causes. At ages 75 and over circulatory deaths are 31,730, 10,075 and 15,642 in the three years, and ill-defined deaths 5,418, 28,481 and 6,278. In 2012 ill-defined deaths are 576 at ages 70-74 and 7,540 at ages 75-79. From 2012 to 2013 ill-defined deaths at 75 and over fall by 22,203, while circulatory deaths rise by 5,567, respiratory deaths by 5,978, digestive deaths by 2,939, endocrine deaths by 715 and the residual group by 6,474. Circulatory deaths below age 75 fall from 44,950 in 2008 to 33,000 in 2012 and 26,008 in 2013. Deaths from all causes at 75 and over stay between 44,131 and 45,821. The write-up replaces the sentence that led from circulatory deaths through ill-defined causes to G93 with these three movements, and it replaces the statement that the circulatory share hardly moved in 2013 with the two opposite steps by age. The table shows at which ages the counts move, and it cannot show which deaths moved.
   c. The sentence that Kazakhstan's rises in diabetes and digestive diseases coincide with the step of 2013 is made exact from `posthoc_death_shares_by_year.csv`: the share of digestive diseases has its largest rise at the step (6.9 % to 10.0 %), and the share of diabetes rises from 0.8 % to 1.5 % at the step and goes on rising in every year to 3.6 % in 2019.
6. Process.
   a. The headline that circulatory disease takes the largest share of YLL counts the three circulatory groups as one. Amendment 7, item 6 introduced that grouping after the results were known. The write-up now says so where the Summary first uses it and points to the registered ranking of the 19 groups.
   b. Who reviewed. The texts said "independent review" without saying who reviewed. The write-up, the Russian summary and the README now say what the first paragraph of this amendment says. The text of amendment 7 stays as it was written.
   c. Registered and not discussed. Section 7, item 3 registered ratios to the Central Asian group CARINFONET and fifteen measures. The write-up discusses four measures (all causes, circulatory diseases, external causes and ill-defined causes) and no ratio to CARINFONET. The other eleven measures and the ratios to CARINFONET are in `sdr_ratios.csv`, and the Limitations now say that the text does not discuss them.
7. The two benchmarks of missing deaths (amendment 7, item 4). The table at the top of the write-up set registration completeness over each latest window (2020-2024 for Kazakhstan and Uzbekistan) beside the GBD ratio over 2020-2023, the last year in GBD 2023, under one label. The GBD row now names its years, and the text says that over 2020-2023 Uzbekistan's completeness is 0.86, where the table shows 0.85 for 2020-2024. Turkmenistan's completeness falls from 0.95 in 1991-1995 to 0.84 in 2011-2015. With each rate divided by completeness its latest all-cause YLL rate is 0.74 of the early one, against 0.66 as registered, and the caveat on falling rates now says so.
8. Russian summary. Three terms were wrong or ambiguous and are corrected: the UN figures for deaths are estimates and were called a forecast; ill-defined causes were named with the word that ICD-10 uses for "unspecified", which the same text uses for B34.2; and the change from ICD-9 to ICD-10 was called a change of version. Several sentences were reworded to match the English text.
9. Checks of the text (amendment 7, item 9). The write-up said that statements which count or rank are tested, which was broader than the tests. It now gives the number of tested statements, names `writeup/claims.csv` as their list, and says that statements outside that list are not tested. `scripts/render_writeup.py` gains two checks. A range of years typed into a template fails unless it is one of two ranges that belong to cited sources, so every period of several years is filled from a table. A placeholder whose name holds a year must stand in a paragraph that names that year; this check works by paragraph and cannot tell which of two years of a paragraph stands beside which value. The sentence on the fewest large disagreements with GBD named Kazakhstan's early window alone, and Uzbekistan's early window has one as well.
10. Figures. Figure 3 breaks its lines between 2012 and 2013, where the cause list changes, and names the nervous system line G00-G98 for the years under list 101, which is the range of category 1058 in Table 8 of the WHO Mortality Database documentation, and G00-G99 from 2013. Figure 5 marks Tajikistan's latest value, which rests on two years. The footer of figure 6 says what "none" means. In figures 1 and 2 the names that lay on lines were moved, and the names of the thresholds stand in the margin.
11. What stays. No question, window, measure, group or rule changes. No derived table other than the new one changes when the scripts are run again.

### Amendment 9 (2026-12-21), an earlier description of Kazakhstan's two shifts

While contacts for outside readers were being checked, an AI agent (Claude) that searched for earlier work found a source that the write-up had missed: OECD Reviews of Health Systems: Kazakhstan 2018, Box 1.2, page 52 (https://doi.org/10.1787/9789264289062-en). The box was read in the OECD's PDF on 2026-12-21. It reports that the standardised death rate of ill-defined causes more than quadrupled between 2006 and 2012 and dropped in 2013, that the fall in cardiovascular deaths which began in 2007 coincided with that rise, that the classification method must have changed between 2012 and 2013, and that the rates of nervous system and genitourinary diseases rose quickly afterwards. It asks how much of the fall in cardiovascular deaths comes from these changes.

1. What was wrong. The write-up said that the series reported to WHO adds the two earlier steps to the published studies, and the Russian summary said the same. Both steps were in print since 2018. The literature check of 2026-12-08 had searched for G93 and for the studies that start in 2014.
2. What changes. The section on Kazakhstan, the Summary, the Sources, the README and the Russian summary now cite the OECD. The write-up states what this analysis adds: the ages at which the counts move in the two steps, the continuation of the series to 2024, and the comparison with the four neighbouring countries.
3. What stays. No number, table, figure, rule or reading changes. The OECD's reading of the steps as a change in classification agrees with the reading in the write-up.

### Amendment 10 (2026-12-21), the deaths by age leave the manifest

Amendment 7, item 13 left open whether the public manifest should keep the deaths by age that were passed to `compute_years_of_life_lost`. On 2026-12-21 the author decided to take them out of the current version of the file and to leave the repository's history as it is. An AI agent (Claude Code) made the change and the checks below.

1. What was wrong. Section 10 says that raw query results stay out of the repository. The column `arguments` of `data/manifest.csv` held deaths by age derived from the WHO Mortality Database for 15,408 calls, and the terms of that database ask that anyone who wants the data be referred to WHO.
2. What changes. In every row of the manifest two columns take the place of `arguments`. The column `query` holds the fields that identify the call: the country, year, sex and cause, or the measure and its settings, and for a YLL call the country, year, sex, cause group and life table. The column `arguments_sha256` holds the SHA-256 of the text that the old column held. The script that writes the manifest refuses to write any other field, and a test reads the committed file and fails if a row holds one.
3. What stays public. The earlier versions of `data/manifest.csv`, from 2026-12-08 to this amendment, remain in the repository's history with the deaths by age in them. Anyone who has the history can read them.
4. What a rebuild can check. The hash holds no retrieval time, so `scripts/check_manifest.py` compares a rebuild with the committed manifest row by row and lists the calls whose arguments differ and the stored answers that have no row. Before this amendment the old column allowed the same comparison on the text itself.
5. What the hash does not hide. Someone who tries out the possible deaths by age of a call can find the ones that give its hash, and the derived tables give each call's total deaths and YLL, which narrows the search. This works for calls with few deaths: of the 15,408 calls, 52 hold five deaths or fewer, 150 hold ten or fewer and 390 hold twenty or fewer. The full deaths by age are in the repository's history in any case.
6. Checks of the change on 2026-12-21. The new columns were made from the text of the old one, and the other columns are the same in all 33,381 rows. The stored answers are still on the author's machine: all 33,381 have the tool, the query and the hash of their row and are the same files byte for byte. The arguments of the 15,408 YLL calls were also built again from the stored answers for deaths by age, and every one gave the hash in the manifest. No new data were downloaded from WHO for these checks.
7. What stays. No stored answer, derived table, figure, number, rule or reading changes. The text above this amendment is not edited, so item 13 of amendment 7 describes the manifest as it was on 2026-12-09.

### Amendment 11 (2026-12-21, before the corrected YLL were computed)

An AI reviewer (Claude), which reviewed amendment 10 at the author's request, found a defect in the code that builds the deaths by age of each cause group. The defect is older than amendment 10 and goes back to the first YLL calls of 2026-12-08. On 2026-12-21 an AI agent (Claude Code) checked it against the stored answers, wrote this amendment and made the change. The defect was found after the results were known. This amendment is committed before the corrected YLL are computed, and the commits that follow it change the code, then the stored answers and the derived tables, then the texts.

1. What was wrong. The WHO GHE loss function has one value for neonatal deaths and one for postneonatal deaths, and `compute_years_of_life_lost` values deaths at age 0 at the mean of the two when a call gives no split of them. `src/cayll/deaths.py` keeps the split of a group when every term with deaths at age 0 reports it, and an answer without deaths at age 0 counts as a split of 0 and 0. An answer that holds no death at all, such as the COVID-19 codes before 2020, has no age groups, and the function that adds up the terms of a group (`combine`) then gave the group no split, where the rule gives a split of 0 and 0. The residual group, all other diseases, is all causes minus every other group (amendment 1, item 4), so it lost its split as well, and its deaths at age 0 were valued at the mean of the two values although the stored answers split them.
2. Which calls. The arguments change in 118 calls with each life table, 236 in all. Every one of them is a call for the residual group in a year with detailed ICD-10 codes (lists 103 and 104): Kazakhstan 2013 to 2019 and 2024 for both sexes, for men and for women, and 2020, 2021 and 2023 for men; Kyrgyzstan 2000 to 2019 for both sexes, for men and for women, and 2020 to 2023 for men; Uzbekistan 2015 to 2023 for both sexes, for men and for women. The group without deaths is COVID-19 in 111 of these calls and maternal conditions for men in 44, both of them in 37. In the other 185 country-years and sexes where a group has no deaths, the answer for all causes gives no split, so the change does nothing there. No group other than the residual group changes. The 118 calls with the WHO loss function hold 3,914 deaths at age 0 for both sexes (541 neonatal and 3,373 postneonatal), 2,571 for men and 1,602 for women. The neonatal and the postneonatal value differ by less than half a year, so the loss given to each of these deaths moves by less than a quarter of a year. The GBD reference life table values every death under one year at the life expectancy at birth, with or without the split, so the 118 calls with that table get new arguments and should give the same YLL.
3. The rule of the fix. A group whose terms report no death of known age has no deaths at age 0, so it gets a split of 0 and 0, as a single answer without deaths at age 0 already did. The split is still dropped when a term with deaths at age 0 does not report it, or when age 0 is not an age group of its own in every term. This is the rule that the documentation of `src/cayll/deaths.py` has stated since its first commit (9828af9, 2026-12-08), and a unit test with a group without deaths checks it.
4. What is computed again. The 236 calls are made again with the server commit that `pyproject.toml` and `uv.lock` pin (27571d0) and with the same two life table files, whose SHA-256 values are given in `data/README.md`. The other 15,172 YLL calls keep their stored answers and their rows of the manifest. The derived tables, the figures and the texts are then built again from the stored answers, with no other change of method.
5. What stays in the history. The rows of the manifest for the 236 replaced answers, with their hashes and retrieval times, and every derived table, figure and text built from those answers remain in the repository's history, and the versions of the manifest before amendment 10 also hold their arguments. The replaced files are kept on the author's machine outside `data/raw/`.
6. How it is reported. Where the write-up, the Russian summary and the manuscript summarise the amendments, they say that amendment 11 corrected the infant split of the residual group on 2026-12-21 and how much the correction changed. Any number of these texts that the correction changes is reported there as corrected by amendment 11.
7. What stays. No question, group, window, measure or rule of the plan changes. The text above this amendment is not edited.
