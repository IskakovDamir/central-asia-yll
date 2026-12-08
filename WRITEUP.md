# Years of life lost in Central Asia, 1991-2024: what registered deaths show, and where they fall short

Damir Iskakov, December 2026. The analysis was made with `who-europe-mcp`, an open-source MCP server that gives AI agents and scripts the WHO Mortality Database and WHO/Europe's health statistics. The analysis plan was committed before any number was computed, and every later change to it is a dated amendment at its end ([ANALYSIS_PLAN.md](ANALYSIS_PLAN.md)). Every number below is filled in from the tables in [data/derived](data/derived) by `scripts/render_writeup.py`, and [writeup/numbers.csv](writeup/numbers.csv) gives the table, row and column of each one.

## Summary

This write-up asks which causes of death cost Kazakhstan, Kyrgyzstan, Tajikistan, Turkmenistan and Uzbekistan the most years of life, how that changed between the early 1990s and the most recent years with data, how the five countries compare with the WHO European Region, and where the registered data are too thin to give an answer. Years of life lost (YLL) count each registered death by the years that a person of that age could still expect to live under a standard life table, so deaths at young ages weigh more than deaths in old age.

- In 1991-1995, respiratory diseases took the largest share of YLL in four of the five countries, from 22.1% in Kyrgyzstan to 27.8% in Turkmenistan, and infectious and parasitic diseases took a further 22.1% in Tajikistan. In the latest windows a circulatory group comes first in Kyrgyzstan, Tajikistan and Uzbekistan, while ill-defined causes come first in Turkmenistan and the residual group of all other diseases in Kazakhstan.
- The age-standardised YLL rate fell in all three countries whose registration is complete enough to compare levels over time: in the latest window it stood at 0.63 of its 1991-1995 value in Kazakhstan, 0.66 in Turkmenistan and 0.60 in Uzbekistan. Kyrgyzstan and Tajikistan registered 0.77 and 0.72 of the deaths that the UN estimates for their latest windows, too few for their rates to be compared.
- Kazakhstan's cause-of-death statistics changed in a way that the cause groups cannot absorb. Deaths coded to diseases of the nervous system rose from 1.0% of registered deaths in 2004 to 19.1% in 2024, most of them under G93 (other disorders of brain, 14.1% of all deaths in 2024), while deaths coded to circulatory diseases fell from 51.1% to 22.2%. None of the other four countries shows this, and Kazakhstan's apparent fall in circulatory YLL is therefore treated as unreliable. Aimyshev and colleagues found the same rise in Kazakhstan's national electronic health records for 2014-2022; the WHO data used here show that it began before 2014 and that the circulatory share fell at the same time.
- All five countries had higher all-cause death rates than the WHO European Region in both periods, and in four of them the gap grew: Kazakhstan's age-standardised death rate went from 1.32 times the regional rate in 1991-1995 to 1.61 times in 2018-2022.
- Against the Global Burden of Disease Study 2023 (GBD), all-cause YLL from registered deaths come within 2% of GBD's estimates for the latest windows of Kazakhstan (1.02), Kyrgyzstan (0.99) and Turkmenistan (0.98), and fall well below them for Tajikistan (0.66) and Uzbekistan (0.75). By cause, the largest gap is in other circulatory diseases, where registered deaths give 1.66 to 5.72 times GBD's YLL, which suggests that GBD moves many of these deaths to other causes.
- The results hold when GBD's reference life table replaces WHO's (the ranking of cause groups keeps a rank correlation of at least 0.993). They depend on how deaths with ill-defined causes are treated in Turkmenistan, where spreading those deaths over the disease groups turns the fall in cerebrovascular YLL into a rise.

## Why this question

Most international summaries of mortality in Central Asia come from modelled estimates such as GBD, which correct the registered data for missing deaths and for causes that cannot be used. This analysis starts from the deaths that the five countries registered and reported to WHO. That shows what the death registers say about the causes of premature death, and it shows, cause by cause and year by year, where the registers cannot be taken at face value. Both matter for anyone who plans health services from national statistics.

## Data and methods

- **Registered deaths** by cause, sex and age come from the raw files of the WHO Mortality Database, read through `who-europe-mcp` (`get_deaths_by_age`). Every answer of the server is stored with its retrieval time, and [data/manifest.csv](data/manifest.csv) lists all 33,381 of them with their SHA-256. The raw answers stay out of the repository under the WHO Mortality Database terms, and the scripts rebuild them from WHO's files.
- **Cause groups.** Nineteen broad groups that add up to all causes are defined for each cause list the countries used: the ICD-9 Basic Tabulation List, the ICD-9 list of some former USSR countries, the condensed ICD-10 list 101 and detailed ICD-10 codes (plan section 4.1 and amendment 1).
- **Years of life lost** multiply the deaths in each age group by the WHO Global Health Estimates standard loss function (WHO methods and data sources for global burden of disease estimates 2000-2023, Table 2.1), without discounting or age weights, through the server's `compute_years_of_life_lost`. Deaths of unspecified age are spread over the age groups in proportion to deaths of known age.
- **Population and estimated deaths** come from the UN World Population Prospects 2024. Registration completeness is registered deaths divided by WPP's estimated deaths for the same country, sex and years.
- **Age standardisation** uses the 1976 European standard population, the one WHO/Europe uses for its age-standardised death rates. WHO/Europe's metadata do not name the year, so the analysis recomputed WHO/Europe's all-cause rates for 130 country-years with both standards and kept the one that matches (`scripts/check_standard_population.py`).
- **Windows.** The early window is 1991-1995. The latest window is the last five years with data for each country: Kazakhstan 2020-2024, Kyrgyzstan 2019-2023, Tajikistan 2018-2022, Turkmenistan 2011-2015 and Uzbekistan 2020-2024. Turkmenistan has reported no deaths to WHO after 2015, so its latest window is ten years older than the others.
- **Rules fixed in advance** (plan section 6): rates are used to compare levels only where registration completeness is 0.80 or more; cause shares and ranks are always reported, with a caveat; a window with ill-defined causes at 20% or more of deaths would lose its detailed ranking (none reached it).
- **Comparisons.** WHO/Europe's own age-standardised death rates from the European mortality database (HFA-MDB) give the regional comparison. The GBD comparison recomputes the registered-death YLL with the GBD 2023 reference life table, so that both sides value a death in the same way, and matches 14 of the 19 groups to GBD causes in a mapping fixed before the comparison was run (amendment 5).

## How far the registered data can be trusted

![Registration completeness by year](figures/fig1_completeness.png)

Kazakhstan registers about as many deaths as the UN estimates (0.97 in its latest window), Turkmenistan and Uzbekistan register 0.84 and 0.85, and Kyrgyzstan and Tajikistan fall below the 0.80 threshold. Kyrgyzstan's ratio has fallen from 0.90 in 2008 to 0.75 in 2023; in 2019 it registered 33,295 deaths against 43,058 estimated by WPP. Tajikistan was already low in the early window (0.64). The UN's estimated deaths are themselves modelled, so the ratio is the distance between the register and the UN's model and carries that model's uncertainty.

![Share of deaths with ill-defined causes by year](figures/fig2_ill_defined.png)

Deaths with ill-defined causes (ICD-10 R00-R99 and their equivalents in the older lists) reach 11.6% of registered deaths in Tajikistan's latest window and 13.5% in Turkmenistan's, so cause shares for these two windows carry a caveat. Kazakhstan's latest window sits just below the 10% caveat line at 9.8%. Deaths of unspecified age are at most 0.2% of deaths in any window and do not affect the results.

![Kazakhstan: circulatory and nervous system deaths](figures/fig3_kazakhstan_coding.png)

Kazakhstan shows a change that the registered plan did not foresee, found after the YLL were computed and reported here as such (amendment 4). From 2011, and faster from 2013 when Kazakhstan moved from the condensed list to detailed ICD-10 codes, the share of deaths coded to diseases of the nervous system grew from about 1% to 19.1% in 2024. Most of the growth is in G93, other disorders of brain, which held 1.6% of deaths in 2013 and 14.1% in 2024 (18,760 deaths). Over the same years the share coded to circulatory diseases fell from 51.1% in 2004 to 22.2% in 2024. In the other four countries nervous system codes stay at or below 3.5% of deaths in every ICD-10 year, apart from Uzbekistan in 2022 (5.0%). The pattern points to a change in how deaths are certified or coded in Kazakhstan; the data cannot say where these deaths would belong under the earlier practice, so no deaths were moved between groups, and Kazakhstan's changes in the circulatory groups and in the residual group are treated as unreliable.

The rise itself has been described before. Aimyshev and colleagues analysed about a million death records from Kazakhstan's Unified National Electronic Health System for 2014-2022 and grouped G93.4, G93.6 and G93.8 into a category of other disorders of the brain, which rose from 13th place among causes of death in 2014 to first in 2020 and 2022. They discuss it as a possible catch-all diagnosis that may hide deaths from cardiovascular and cerebrovascular disease, and call for better cause-of-death coding. The data reported to WHO add three things to their account: the rise began before 2014 (from 2011, and faster from 2013); the share of deaths coded to circulatory diseases fell over the same years; and the four neighbouring countries show no such rise.

## What costs the most years of life

![Share of YLL by cause group, early and latest window](figures/fig4_yll_shares.png)

In 1991-1995, respiratory diseases took 22.1% of YLL in Kyrgyzstan, 26.4% in Tajikistan, 27.8% in Turkmenistan and 27.7% in Uzbekistan, the largest share in each. Infectious and parasitic diseases added 22.1% in Tajikistan, 15.4% in Turkmenistan and 9.9% in Uzbekistan. Kazakhstan already had an older profile, led by ischaemic heart disease (15.8%). A registered death in Tajikistan cost 52.5 years of life on average in 1991-1995 and 33.1 in 2018-2022, a sign that deaths there have moved to older ages.

In the latest windows the profile is that of chronic disease. Ischaemic heart disease leads in Kyrgyzstan (19.3%), followed by perinatal conditions (13.8%). Other circulatory diseases lead in Tajikistan (14.4%) and Uzbekistan (21.9%, with ischaemic heart disease next at 19.0%); in Uzbekistan the stored answers show that the most frequent code in this group, in every year with data, is hypertensive heart disease (I11). In Turkmenistan, ill-defined causes take the largest share (13.2%), just ahead of ischaemic heart disease (13.0%). In Kazakhstan the residual group of all other diseases comes first (17.0%), which is the coding change described above.

For the three countries whose rates can be compared over time, the age-standardised YLL rate of respiratory diseases in the latest window was 0.66 of its 1991-1995 value in Kazakhstan, 0.26 in Turkmenistan and 0.26 in Uzbekistan, and that of infectious and parasitic diseases 0.22, 0.21 and 0.26. Ischaemic heart disease fell to 0.55 of its early value in Turkmenistan and 0.55 in Uzbekistan; Kazakhstan's 0.23 is affected by the coding change. Some groups rose: other circulatory diseases in Uzbekistan (2.48 times the early rate), diabetes in Kazakhstan (1.92) and Uzbekistan (1.47), digestive diseases in Kazakhstan (1.52) and perinatal conditions in Turkmenistan (1.33). Every early window uses ICD-9 and every latest window ICD-10, so small changes in a group are not read as real.

## Between the countries

Among the three countries whose latest windows meet the completeness rule, Turkmenistan has the highest age-standardised YLL rate (29,686 per 100,000 in 2011-2015), ahead of Kazakhstan (25,471) and Uzbekistan (22,612), both in 2020-2024. The latest windows lie a decade apart, so the ranking compares each country's most recent record. Ischaemic heart disease costs 6,296 years per 100,000 in Turkmenistan and 5,323 in Uzbekistan against 1,851 in Kazakhstan, where the coding change is likely to lower the figure. Kazakhstan has the highest rates of transport injuries (662) and suicide (472), against 439 and 328 in Uzbekistan and 154 and 115 in Turkmenistan.

## Against the WHO European Region

![Age-standardised death rates as a ratio to the WHO European Region](figures/fig5_sdr_ratio.png)

WHO/Europe's own age-standardised death rates put every country above the regional average for all causes in both periods. The ratio grew from 1.32 to 1.61 in Kazakhstan, from 1.31 to 1.48 in Kyrgyzstan, from 1.17 to 1.37 in Tajikistan and from 1.19 to 1.31 in Uzbekistan, and changed little in Turkmenistan (1.44 and 1.39). In the four countries where the ratio grew, the region's death rate fell faster than the country's own. The latest years that HFA-MDB holds differ by country (2018-2022 for Kazakhstan and Kyrgyzstan, 2016-2017 for Tajikistan, 2009-2013 for Turkmenistan and 2015-2019 for Uzbekistan), and Tajikistan's two years fall short of the three-year rule (amendment 3).

For circulatory diseases the latest ratios are 2.58 in Kyrgyzstan, 2.22 in Uzbekistan, 1.90 in Tajikistan and 1.84 in Turkmenistan, and only 1.07 in Kazakhstan, which matches the coding change there. External causes put Kazakhstan at 1.81 times the regional rate and Tajikistan at 0.37; so low a rate for Tajikistan, together with its low completeness, may reflect injury deaths that are never registered. Deaths with ill-defined causes are 4.01 times the regional rate in Tajikistan, 2.91 in Turkmenistan and 2.75 in Kazakhstan, and 0.23 in Uzbekistan.

## Against the Global Burden of Disease Study 2023

![Registered-death YLL divided by GBD 2023 YLL](figures/fig6_gbd_ratio.png)

For all causes, the registered deaths give between 0.77 (Tajikistan) and 1.01 (Turkmenistan) of GBD's YLL in the early window, and in the latest windows 1.02 for Kazakhstan, 0.99 for Kyrgyzstan, 0.98 for Turkmenistan, 0.75 for Uzbekistan and 0.66 for Tajikistan. GBD adds deaths that it estimates were never registered, which fits the lower ratios where completeness is lower. The ranking of the compared cause groups agrees well between the two sources, with Spearman rank correlations from 0.67 to 0.96.

The causes differ more than the totals. Other circulatory diseases are 1.66 to 5.72 times GBD's figure in every country and window. GBD moves deaths whose codes it considers too unspecific to the causes it estimates behind them, and this group holds many such codes, so part of the gap is likely to come from that step; the exports do not show which codes GBD moved for these countries. Ischaemic heart disease in Kazakhstan's latest window is 0.47 of GBD's figure, in line with the coding change. Registered COVID-19 deaths give 0.26 of GBD's YLL in Kazakhstan and 0.22 in Kyrgyzstan, and Tajikistan and Uzbekistan registered no deaths under the COVID-19 codes (U07) in the files WHO holds. Perinatal conditions in Tajikistan (0.37) and Uzbekistan (0.41) are far below GBD's estimates. The comparison shows where the two sources part and leaves open which of them is closer to the true burden.

Source: Institute for Health Metrics and Evaluation. Used with permission. All rights reserved.

## Sensitivity analyses

Three checks were fixed before they were run (amendment 6). Replacing the WHO loss function with GBD's reference life table hardly changes the ranking of cause groups (rank correlation with the main analysis at least 0.993). Replacing each latest window with pre-pandemic years (2015-2019, or 2016-2019 for Tajikistan, while Turkmenistan keeps 2011-2015) changes the ranking more (at least 0.864) and reverses one usable change: suicide in Uzbekistan falls by 86 years per 100,000 in the main analysis and stays practically level (a rise of 0.2) when the pre-pandemic years are used, so the fall comes from the years 2020-2024. Spreading ill-defined deaths over the disease groups matters most where those deaths are common (rank correlation down to 0.642 for Turkmenistan's men): Turkmenistan's cerebrovascular YLL rate then rises by 144 per 100,000 instead of falling by 196, so its circulatory trend cannot be read without knowing what its ill-defined deaths were.

## Limitations

- The analysis counts registered deaths. Where registration is incomplete, as in Kyrgyzstan's and Tajikistan's latest windows, rates are too low and are not compared, and missing deaths may differ by cause.
- Completeness is measured against the UN's modelled deaths, which carry their own uncertainty.
- Changes between the windows cross the switch from ICD-9 to ICD-10, and in Kazakhstan a change in coding practice, so only large changes are read.
- The latest windows cover different years, from 2011-2015 in Turkmenistan to 2020-2024 in Kazakhstan and Uzbekistan, and four of them include the COVID-19 pandemic.
- WPP's figures for 2024 are projections.
- The analysis is descriptive: it makes no significance tests, causal claims or forecasts, and it does not fill missing years.

## Reproduce it

```bash
git clone https://github.com/IskakovDamir/central-asia-yll
cd central-asia-yll
uv venv && uv pip install -e ".[test,figures]"
uv run python scripts/pull_deaths.py      # stores every answer of who-europe-mcp and the manifest
uv run python scripts/quality.py
uv run python scripts/pull_yll.py
uv run python scripts/yll_tables.py who_ghe
uv run python scripts/sections.py
uv run python scripts/figures.py
uv run python scripts/render_writeup.py --check
```

The GBD parts need the two GBD Results exports and the GBD 2023 reference life table, which IHME's user agreement does not allow to be redistributed; `gbd-data/SOURCE.md` in the workspace records how they were requested, and the scripts take their path as an argument.

## Sources

- World Health Organization. WHO Mortality Database, raw data files, downloaded through `who-europe-mcp` in December 2026.
- World Health Organization. WHO methods and data sources for global burden of disease estimates 2000-2023. Global Health Estimates Technical Paper WHO/HSD/DDA/GHE/2026.3. Geneva: WHO; September 2026. Table 2.1.
- WHO Regional Office for Europe. European mortality database (HFA-MDB), through the WHO/Europe data warehouse API, December 2026. Licence CC BY-NC-SA 3.0 IGO.
- United Nations, Department of Economic and Social Affairs, Population Division (2024). World Population Prospects 2024, Online Edition. Licence CC BY 3.0 IGO.
- Global Burden of Disease Collaborative Network. Global Burden of Disease Study 2023 (GBD 2023) Results. Seattle, United States: Institute for Health Metrics and Evaluation (IHME), 2024. Available from https://vizhub.healthdata.org/gbd-results/.
- Global Burden of Disease Collaborative Network, Institute for Health Metrics and Evaluation (IHME). Global Burden of Disease Study 2023 (GBD 2023) Demographics 1950-2023. Seattle, United States of America: IHME, 2025. https://doi.org/10.6069/6HTR-RB51.
- Eurostat. Revision of the European Standard Population: report of Eurostat's task force. Methodologies and Working papers KS-RA-13-028, 2013 (source of the 1976 European standard population).
- Aimyshev T, Zhakhina G, Yerdessov S, Akhmedullin R, Galiyeva D, Yergaliyev K, Sarria-Santamera A, Semenova Y, Gaipov A. Mortality trends in Kazakhstan: insights from a million of deaths from 2014 to 2022. BMC Public Health. 2025;25:2312. https://doi.org/10.1186/s12889-025-23346-3.
