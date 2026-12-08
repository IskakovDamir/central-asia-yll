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
