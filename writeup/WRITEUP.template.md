# Years of life lost in Central Asia, 1991-2024: what registered deaths show, and where they fall short

Damir Iskakov, December 2026. The analysis was made with `who-europe-mcp`, an open-source MCP server that gives AI agents and scripts the WHO Mortality Database and WHO/Europe's health statistics. The analysis plan was committed before any number was computed, and every later change to it is a dated amendment at its end ([ANALYSIS_PLAN.md](ANALYSIS_PLAN.md)). Every number below is filled in from the tables in [data/derived](data/derived) by `scripts/render_writeup.py`, and [writeup/numbers.csv](writeup/numbers.csv) gives the table, row and column of each one.

## Summary

This write-up asks which causes of death cost Kazakhstan, Kyrgyzstan, Tajikistan, Turkmenistan and Uzbekistan the most years of life, how that changed between the early 1990s and the most recent years with data, how the five countries compare with the WHO European Region, and where the registered data are too thin to give an answer. Years of life lost (YLL) count each registered death by the years that a person of that age could still expect to live under a standard life table, so deaths at young ages weigh more than deaths in old age.

- In 1991-1995, respiratory diseases took the largest share of YLL in four of the five countries, from {{kgz_early_share_respiratory}} in Kyrgyzstan to {{tkm_early_share_respiratory}} in Turkmenistan, and infectious and parasitic diseases took a further {{tjk_early_share_infectious}} in Tajikistan. In the latest windows a circulatory group comes first in Kyrgyzstan, Tajikistan and Uzbekistan, while ill-defined causes come first in Turkmenistan and the residual group of all other diseases in Kazakhstan.
- The age-standardised YLL rate fell in all three countries whose registration is complete enough to compare levels over time: in the latest window it stood at {{kaz_ratio_all_causes}} of its 1991-1995 value in Kazakhstan, {{tkm_ratio_all_causes}} in Turkmenistan and {{uzb_ratio_all_causes}} in Uzbekistan. Kyrgyzstan and Tajikistan registered {{kgz_latest_completeness}} and {{tjk_latest_completeness}} of the deaths that the UN estimates for their latest windows, too few for their rates to be compared.
- Kazakhstan's cause-of-death statistics changed in a way that the cause groups cannot absorb. Deaths coded to diseases of the nervous system rose from {{kaz_g_2004}} of registered deaths in 2004 to {{kaz_g_2024}} in 2024, most of them under G93 (other disorders of brain, {{kaz_g93_2024}} of all deaths in 2024), while deaths coded to circulatory diseases fell from {{kaz_circ_2004}} to {{kaz_circ_2024}}. None of the other four countries shows this, and Kazakhstan's apparent fall in circulatory YLL is therefore treated as unreliable. Aimyshev and colleagues found the same rise in Kazakhstan's national electronic health records for 2014-2022; the WHO data used here show that it began before 2014 and that the circulatory share fell at the same time.
- All five countries had higher all-cause death rates than the WHO European Region in both periods, and in four of them the gap grew: Kazakhstan's age-standardised death rate went from {{kaz_sdr_all_early}} times the regional rate in 1991-1995 to {{kaz_sdr_all_latest}} times in 2018-2022.
- Against the Global Burden of Disease Study 2023 (GBD), all-cause YLL from registered deaths come within 2% of GBD's estimates for the latest windows of Kazakhstan ({{kaz_gbd_all_latest}}), Kyrgyzstan ({{kgz_gbd_all_latest}}) and Turkmenistan ({{tkm_gbd_all_latest}}), and fall well below them for Tajikistan ({{tjk_gbd_all_latest}}) and Uzbekistan ({{uzb_gbd_all_latest}}). By cause, the largest gap is in other circulatory diseases, where registered deaths give {{gbd_othercirc_min}} to {{gbd_othercirc_max}} times GBD's YLL, which suggests that GBD moves many of these deaths to other causes.
- The results hold when GBD's reference life table replaces WHO's (the ranking of cause groups keeps a rank correlation of at least {{rho_gbd_life_table_min}}). They depend on how deaths with ill-defined causes are treated in Turkmenistan, where spreading those deaths over the disease groups turns the fall in cerebrovascular YLL into a rise.

## Why this question

Most international summaries of mortality in Central Asia come from modelled estimates such as GBD, which correct the registered data for missing deaths and for causes that cannot be used. This analysis starts from the deaths that the five countries registered and reported to WHO. That shows what the death registers say about the causes of premature death, and it shows, cause by cause and year by year, where the registers cannot be taken at face value. Both matter for anyone who plans health services from national statistics.

## Data and methods

- **Registered deaths** by cause, sex and age come from the raw files of the WHO Mortality Database, read through `who-europe-mcp` (`get_deaths_by_age`). Every answer of the server is stored with its retrieval time, and [data/manifest.csv](data/manifest.csv) lists all {{manifest_rows}} of them with their SHA-256. The raw answers stay out of the repository under the WHO Mortality Database terms, and the scripts rebuild them from WHO's files.
- **Cause groups.** Nineteen broad groups that add up to all causes are defined for each cause list the countries used: the ICD-9 Basic Tabulation List, the ICD-9 list of some former USSR countries, the condensed ICD-10 list 101 and detailed ICD-10 codes (plan section 4.1 and amendment 1).
- **Years of life lost** multiply the deaths in each age group by the WHO Global Health Estimates standard loss function (WHO methods and data sources for global burden of disease estimates 2000-2023, Table 2.1), without discounting or age weights, through the server's `compute_years_of_life_lost`. Deaths of unspecified age are spread over the age groups in proportion to deaths of known age.
- **Population and estimated deaths** come from the UN World Population Prospects 2024. Registration completeness is registered deaths divided by WPP's estimated deaths for the same country, sex and years.
- **Age standardisation** uses the 1976 European standard population, the one WHO/Europe uses for its age-standardised death rates. WHO/Europe's metadata do not name the year, so the analysis recomputed WHO/Europe's all-cause rates for 130 country-years with both standards and kept the one that matches (`scripts/check_standard_population.py`).
- **Windows.** The early window is 1991-1995. The latest window is the last five years with data for each country: Kazakhstan {{kaz_latest_years}}, Kyrgyzstan {{kgz_latest_years}}, Tajikistan {{tjk_latest_years}}, Turkmenistan {{tkm_latest_years}} and Uzbekistan {{uzb_latest_years}}. Turkmenistan has reported no deaths to WHO after 2015, so its latest window is ten years older than the others.
- **Rules fixed in advance** (plan section 6): rates are used to compare levels only where registration completeness is 0.80 or more; cause shares and ranks are always reported, with a caveat; a window with ill-defined causes at 20% or more of deaths would lose its detailed ranking (none reached it).
- **Comparisons.** WHO/Europe's own age-standardised death rates from the European mortality database (HFA-MDB) give the regional comparison. The GBD comparison recomputes the registered-death YLL with the GBD 2023 reference life table, so that both sides value a death in the same way, and matches 14 of the 19 groups to GBD causes in a mapping fixed before the comparison was run (amendment 5).

## How far the registered data can be trusted

![Registration completeness by year](figures/fig1_completeness.png)

Kazakhstan registers about as many deaths as the UN estimates ({{kaz_latest_completeness}} in its latest window), Turkmenistan and Uzbekistan register {{tkm_latest_completeness}} and {{uzb_latest_completeness}}, and Kyrgyzstan and Tajikistan fall below the 0.80 threshold. Kyrgyzstan's ratio has fallen from {{kgz_2008_completeness}} in 2008 to {{kgz_2023_completeness}} in 2023; in 2019 it registered {{kgz_2019_registered}} deaths against {{kgz_2019_wpp}} estimated by WPP. Tajikistan was already low in the early window ({{tjk_early_completeness}}). The UN's estimated deaths are themselves modelled, so the ratio is the distance between the register and the UN's model and carries that model's uncertainty.

![Share of deaths with ill-defined causes by year](figures/fig2_ill_defined.png)

Deaths with ill-defined causes (ICD-10 R00-R99 and their equivalents in the older lists) reach {{tjk_latest_illdef}} of registered deaths in Tajikistan's latest window and {{tkm_latest_illdef}} in Turkmenistan's, so cause shares for these two windows carry a caveat. Kazakhstan's latest window sits just below the 10% caveat line at {{kaz_latest_illdef}}. Deaths of unspecified age are at most {{max_unspecified}} of deaths in any window and do not affect the results.

![Kazakhstan: circulatory and nervous system deaths](figures/fig3_kazakhstan_coding.png)

Kazakhstan shows a change that the registered plan did not foresee, found after the YLL were computed and reported here as such (amendment 4). From 2011, and faster from 2013 when Kazakhstan moved from the condensed list to detailed ICD-10 codes, the share of deaths coded to diseases of the nervous system grew from about 1% to {{kaz_g_2024}} in 2024. Most of the growth is in G93, other disorders of brain, which held {{kaz_g93_2013}} of deaths in 2013 and {{kaz_g93_2024}} in 2024 ({{kaz_g93_deaths_2024}} deaths). Over the same years the share coded to circulatory diseases fell from {{kaz_circ_2004}} in 2004 to {{kaz_circ_2024}} in 2024. In the other four countries nervous system codes stay at or below {{others_g_max}} of deaths in every ICD-10 year, apart from Uzbekistan in 2022 ({{uzb_g_2022}}). The pattern points to a change in how deaths are certified or coded in Kazakhstan; the data cannot say where these deaths would belong under the earlier practice, so no deaths were moved between groups, and Kazakhstan's changes in the circulatory groups and in the residual group are treated as unreliable.

The rise itself has been described before. Aimyshev and colleagues analysed about a million death records from Kazakhstan's Unified National Electronic Health System for 2014-2022 and grouped G93.4, G93.6 and G93.8 into a category of other disorders of the brain, which rose from 13th place among causes of death in 2014 to first in 2020 and 2022. They discuss it as a possible catch-all diagnosis that may hide deaths from cardiovascular and cerebrovascular disease, and call for better cause-of-death coding. The data reported to WHO add three things to their account: the rise began before 2014 (from 2011, and faster from 2013); the share of deaths coded to circulatory diseases fell over the same years; and the four neighbouring countries show no such rise.

## What costs the most years of life

![Share of YLL by cause group, early and latest window](figures/fig4_yll_shares.png)

In 1991-1995, respiratory diseases took {{kgz_early_share_respiratory}} of YLL in Kyrgyzstan, {{tjk_early_share_respiratory}} in Tajikistan, {{tkm_early_share_respiratory}} in Turkmenistan and {{uzb_early_share_respiratory}} in Uzbekistan, the largest share in each. Infectious and parasitic diseases added {{tjk_early_share_infectious}} in Tajikistan, {{tkm_early_share_infectious}} in Turkmenistan and {{uzb_early_share_infectious}} in Uzbekistan. Kazakhstan already had an older profile, led by ischaemic heart disease ({{kaz_early_share_ihd}}). A registered death in Tajikistan cost {{tjk_early_ypd}} years of life on average in 1991-1995 and {{tjk_latest_ypd}} in 2018-2022, a sign that deaths there have moved to older ages.

In the latest windows the profile is that of chronic disease. Ischaemic heart disease leads in Kyrgyzstan ({{kgz_latest_share_ihd}}), followed by perinatal conditions ({{kgz_latest_share_perinatal}}). Other circulatory diseases lead in Tajikistan ({{tjk_latest_share_other_circulatory}}) and Uzbekistan ({{uzb_latest_share_other_circulatory}}, with ischaemic heart disease next at {{uzb_latest_share_ihd}}); in Uzbekistan the stored answers show that the most frequent code in this group, in every year with data, is hypertensive heart disease (I11). In Turkmenistan, ill-defined causes take the largest share ({{tkm_latest_share_ill_defined}}), just ahead of ischaemic heart disease ({{tkm_latest_share_ihd}}). In Kazakhstan the residual group of all other diseases comes first ({{kaz_latest_share_all_other}}), which is the coding change described above.

For the three countries whose rates can be compared over time, the age-standardised YLL rate of respiratory diseases in the latest window was {{kaz_ratio_respiratory}} of its 1991-1995 value in Kazakhstan, {{tkm_ratio_respiratory}} in Turkmenistan and {{uzb_ratio_respiratory}} in Uzbekistan, and that of infectious and parasitic diseases {{kaz_ratio_infectious}}, {{tkm_ratio_infectious}} and {{uzb_ratio_infectious}}. Ischaemic heart disease fell to {{tkm_ratio_ihd}} of its early value in Turkmenistan and {{uzb_ratio_ihd}} in Uzbekistan; Kazakhstan's {{kaz_ratio_ihd}} is affected by the coding change. Some groups rose: other circulatory diseases in Uzbekistan ({{uzb_ratio_other_circulatory}} times the early rate), diabetes in Kazakhstan ({{kaz_ratio_diabetes}}) and Uzbekistan ({{uzb_ratio_diabetes}}), digestive diseases in Kazakhstan ({{kaz_ratio_digestive}}) and perinatal conditions in Turkmenistan ({{tkm_ratio_perinatal}}). Every early window uses ICD-9 and every latest window ICD-10, so small changes in a group are not read as real.

## Between the countries

Among the three countries whose latest windows meet the completeness rule, Turkmenistan has the highest age-standardised YLL rate ({{tkm_between_all_causes}} per 100,000 in 2011-2015), ahead of Kazakhstan ({{kaz_between_all_causes}}) and Uzbekistan ({{uzb_between_all_causes}}), both in 2020-2024. The latest windows lie a decade apart, so the ranking compares each country's most recent record. Ischaemic heart disease costs {{tkm_between_ihd}} years per 100,000 in Turkmenistan and {{uzb_between_ihd}} in Uzbekistan against {{kaz_between_ihd}} in Kazakhstan, where the coding change is likely to lower the figure. Kazakhstan has the highest rates of transport injuries ({{kaz_between_transport}}) and suicide ({{kaz_between_suicide}}), against {{uzb_between_transport}} and {{uzb_between_suicide}} in Uzbekistan and {{tkm_between_transport}} and {{tkm_between_suicide}} in Turkmenistan.

## Against the WHO European Region

![Age-standardised death rates as a ratio to the WHO European Region](figures/fig5_sdr_ratio.png)

WHO/Europe's own age-standardised death rates put every country above the regional average for all causes in both periods. The ratio grew from {{kaz_sdr_all_early}} to {{kaz_sdr_all_latest}} in Kazakhstan, from {{kgz_sdr_all_early}} to {{kgz_sdr_all_latest}} in Kyrgyzstan, from {{tjk_sdr_all_early}} to {{tjk_sdr_all_latest}} in Tajikistan and from {{uzb_sdr_all_early}} to {{uzb_sdr_all_latest}} in Uzbekistan, and changed little in Turkmenistan ({{tkm_sdr_all_early}} and {{tkm_sdr_all_latest}}). In the four countries where the ratio grew, the region's death rate fell faster than the country's own. The latest years that HFA-MDB holds differ by country (2018-2022 for Kazakhstan and Kyrgyzstan, 2016-2017 for Tajikistan, 2009-2013 for Turkmenistan and 2015-2019 for Uzbekistan), and Tajikistan's two years fall short of the three-year rule (amendment 3).

For circulatory diseases the latest ratios are {{kgz_sdr_circ_latest}} in Kyrgyzstan, {{uzb_sdr_circ_latest}} in Uzbekistan, {{tjk_sdr_circ_latest}} in Tajikistan and {{tkm_sdr_circ_latest}} in Turkmenistan, and only {{kaz_sdr_circ_latest}} in Kazakhstan, which matches the coding change there. External causes put Kazakhstan at {{kaz_sdr_ext_latest}} times the regional rate and Tajikistan at {{tjk_sdr_ext_latest}}; so low a rate for Tajikistan, together with its low completeness, may reflect injury deaths that are never registered. Deaths with ill-defined causes are {{tjk_sdr_ill_latest}} times the regional rate in Tajikistan, {{tkm_sdr_ill_latest}} in Turkmenistan and {{kaz_sdr_ill_latest}} in Kazakhstan, and {{uzb_sdr_ill_latest}} in Uzbekistan.

## Against the Global Burden of Disease Study 2023

![Registered-death YLL divided by GBD 2023 YLL](figures/fig6_gbd_ratio.png)

For all causes, the registered deaths give between {{tjk_gbd_all_early}} (Tajikistan) and {{tkm_gbd_all_early}} (Turkmenistan) of GBD's YLL in the early window, and in the latest windows {{kaz_gbd_all_latest}} for Kazakhstan, {{kgz_gbd_all_latest}} for Kyrgyzstan, {{tkm_gbd_all_latest}} for Turkmenistan, {{uzb_gbd_all_latest}} for Uzbekistan and {{tjk_gbd_all_latest}} for Tajikistan. GBD adds deaths that it estimates were never registered, which fits the lower ratios where completeness is lower. The ranking of the compared cause groups agrees well between the two sources, with Spearman rank correlations from {{gbd_rho_min}} to {{gbd_rho_max}}.

The causes differ more than the totals. Other circulatory diseases are {{gbd_othercirc_min}} to {{gbd_othercirc_max}} times GBD's figure in every country and window. GBD moves deaths whose codes it considers too unspecific to the causes it estimates behind them, and this group holds many such codes, so part of the gap is likely to come from that step; the exports do not show which codes GBD moved for these countries. Ischaemic heart disease in Kazakhstan's latest window is {{kaz_gbd_ihd_latest}} of GBD's figure, in line with the coding change. Registered COVID-19 deaths give {{kaz_gbd_covid_latest}} of GBD's YLL in Kazakhstan and {{kgz_gbd_covid_latest}} in Kyrgyzstan, and Tajikistan and Uzbekistan registered no deaths under the COVID-19 codes (U07) in the files WHO holds. Perinatal conditions in Tajikistan ({{tjk_gbd_perinatal_latest}}) and Uzbekistan ({{uzb_gbd_perinatal_latest}}) are far below GBD's estimates. The comparison shows where the two sources part and leaves open which of them is closer to the true burden.

Source: Institute for Health Metrics and Evaluation. Used with permission. All rights reserved.

## Sensitivity analyses

Three checks were fixed before they were run (amendment 6). Replacing the WHO loss function with GBD's reference life table hardly changes the ranking of cause groups (rank correlation with the main analysis at least {{rho_gbd_life_table_min}}). Replacing each latest window with pre-pandemic years (2015-2019, or 2016-2019 for Tajikistan, while Turkmenistan keeps 2011-2015) changes the ranking more (at least {{rho_pre_pandemic_min}}) and reverses one usable change: suicide in Uzbekistan falls by {{uzb_prepandemic_suicide_main}} years per 100,000 in the main analysis and stays practically level (a rise of {{uzb_prepandemic_suicide_sens}}) when the pre-pandemic years are used, so the fall comes from the years 2020-2024. Spreading ill-defined deaths over the disease groups matters most where those deaths are common (rank correlation down to {{rho_ill_defined_spread_min}} for Turkmenistan's men): Turkmenistan's cerebrovascular YLL rate then rises by {{tkm_spread_cereb_sens}} per 100,000 instead of falling by {{tkm_spread_cereb_main}}, so its circulatory trend cannot be read without knowing what its ill-defined deaths were.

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
