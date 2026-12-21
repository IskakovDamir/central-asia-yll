# Years of life lost in Central Asia, 1991-2024: what registered deaths show, and where they fall short

Damir Iskakov, December 2026; revised twice on 9 December 2026 and corrected on 21 December 2026, when an earlier description of Kazakhstan's two shifts by the OECD was found and cited (amendment 9). On that day the deaths by age were also taken out of the manifest of stored answers, which changes no result (amendment 10). Amendment 11, of the same day, corrected a defect in the code: where another cause group had no deaths, the residual group of all other diseases lost the split of its deaths under one year into neonatal and postneonatal deaths, and these deaths were valued at the mean of the two losses. The 118 YLL calls concerned were made again with each life table. With the WHO loss function their YLL changed by at most 0.03%, with GBD's life table, which does not use the split, they gave the same YLL, and no rank of the main analysis changed. The numbers of this text that the correction changed are marked as corrected by amendment 11. Amendment 12, also of 21 December 2026, brought this write-up in line with the manuscript that was drafted from the same analysis that day and reviewed by AI agents ([paper/manuscript.md](paper/manuscript.md)). Since then the write-up says that the gap to the WHO European Region widened in Uzbekistan by the UN-based benchmark of completeness, and that nothing is concluded about Kyrgyzstan's gap. It gives Kyrgyzstan's caveat with both benchmarks, describes the first of Kazakhstan's two shifts as progressive, speaks of many deaths under B34.2 in Uzbekistan where it spoke of a surge, reads Uzbekistan's deaths under other circulatory codes without saying which cause they would earlier have had, and cites WHO's ICD-10 (Version 2019) for the exclusion of B34.2 from the COVID-19 codes. No derived table and no number that the text already gave changed. Each of the two revisions followed a review that an AI model (Claude) made at the author's request, run as a separate reviewer that was given the repository and not the reasoning behind the write-up. No human expert has reviewed the write-up yet. The analysis was made with `who-europe-mcp`, an open-source MCP server that gives AI agents and scripts the WHO Mortality Database and WHO/Europe's health statistics. The analysis plan ([ANALYSIS_PLAN.md](ANALYSIS_PLAN.md)) was committed before the first stored answer was retrieved, and every later change to it is a dated amendment at its end. Amendments 7 and 8 record what the two revisions changed. Everything they added was decided after the results were known and is marked post hoc below.

Every result in the text is filled in from the tables in [data/derived](data/derived) by `scripts/render_writeup.py`, and [writeup/numbers.csv](writeup/numbers.csv) gives the table, row and column of each one. The numbers that are typed by hand are years that label a value, constants of the plan, codes of classifications, references to the plan, dates, and figures from cited papers; the same file lists these forms with their sources, and the script fails on any other typed number. A period of several years is filled in from the tables as well, apart from the periods of two cited sources. The same script tests 82 statements that count or rank against the tables and lists them in [writeup/claims.csv](writeup/claims.csv). Statements outside that list are not tested.

## The results in one table

|  | Kazakhstan | Kyrgyzstan | Tajikistan | Turkmenistan | Uzbekistan |
| --- | --- | --- | --- | --- | --- |
| Latest window | 2020-2024 | 2019-2023 | 2018-2022 | 2011-2015 | 2020-2024 |
| Registered deaths as a share of the UN's estimate, latest window | 0.97 | 0.77 | 0.72 | 0.84 | 0.85 |
| Registered YLL as a share of GBD's estimate, latest window (2020-2023 for Kazakhstan and Uzbekistan, the last year in GBD 2023) | 1.02 | 0.99 | 0.66 | 0.98 | 0.75 |
| Largest cause group by YLL in 1991-1995, circulatory disease as one group | circulatory disease, 30.9% | circulatory disease, 24.4% | respiratory diseases, 26.4% | respiratory diseases, 27.8% | respiratory diseases, 27.7% |
| Largest cause group by YLL in the latest window, circulatory disease as one group | circulatory disease, 21.5% | circulatory disease, 34.2% | circulatory disease, 36.1% | circulatory disease, 30.1% | circulatory disease, 46.2% |
| Age-standardised YLL rate, latest window as a share of 1991-1995 | 0.63 | not compared | not compared | 0.66 | 0.60 |
| All-cause death rate relative to the WHO European Region, 1991-1995 | 1.32 | 1.31 | 1.17 | 1.44 | 1.19 |
| The same in the last years before 2020 | 1.46 (2015-2019) | 1.40 (2015-2019) | 1.37 (2016-2017) | 1.39 (2009-2013) | 1.31 (2015-2019) |
| Main caveat | two shifts in the shares of the cause groups, read here as changes in coding; many deaths coded G93 or R00-R99 | registered deaths below 0.80 of the UN's estimate and falling against it; the GBD benchmark is 0.99 | registration below the rule in both windows; years without data | no data after the latest window; many ill-defined causes | no death under the COVID-19 codes and many under B34.2; many deaths under other circulatory codes; the two benchmarks disagree |

Source: Institute for Health Metrics and Evaluation. Used with permission. All rights reserved.

The second and third rows are two different benchmarks of how many deaths the registers miss, and they disagree for Kyrgyzstan and Uzbekistan (see "How far the registered data can be trusted"). The second row covers each latest window in full. The third row ends in 2023 for Kazakhstan and Uzbekistan, and over 2020-2023 Uzbekistan's first benchmark is 0.86, where the table shows 0.85 for 2020-2024. Rates are compared over time only where the first benchmark is 0.80 or more in both windows, a rule fixed in the plan. The rows on the largest cause group count circulatory disease as one group, a grouping chosen after the results (post hoc).

## Summary

This write-up asks which causes of death cost Kazakhstan, Kyrgyzstan, Tajikistan, Turkmenistan and Uzbekistan the most years of life, how that changed between the early 1990s and the most recent years with data, how the five countries compare with the WHO European Region, and where the registered data are too thin to give an answer. Years of life lost (YLL) count each registered death by the years that a person of that age could still expect to live under a standard life table, so deaths at young ages weigh more than deaths in old age. Each finding below is followed by the caveat that limits it most.

- **Circulatory disease takes the largest share of YLL in all five latest windows** when its three groups are counted together (a grouping chosen after the results, post hoc; the registered ranking of the 19 groups follows in the section on causes), from 21.5% in Kazakhstan to 46.2% in Uzbekistan. In 1991-1995 respiratory diseases led in Tajikistan, Turkmenistan and Uzbekistan, and circulatory disease led in Kazakhstan and Kyrgyzstan. *Caveat:* these are shares of registered deaths. Ill-defined causes hold 11.6% of registered deaths in Tajikistan's latest window and 13.5% in Turkmenistan's, and Kazakhstan's circulatory share is affected by the shifts described in the third point.
- **The age-standardised YLL rate fell in the three countries whose registration meets the completeness rule in both windows.** In the latest window it stood at 0.63 of its 1991-1995 value in Kazakhstan, 0.66 in Turkmenistan and 0.60 in Uzbekistan. *Caveat:* Kyrgyzstan and Tajikistan registered 0.77 and 0.72 of the deaths that the UN estimates for their latest windows, so their rates are left out. Uzbekistan meets the rule, yet its registered YLL are 0.75 of what GBD estimates for 2020-2023, so part of its fall may be deaths that were never registered. Turkmenistan's completeness falls from 0.95 to 0.84 between the windows, and with each rate divided by completeness its latest rate is 0.74 of the early one, against 0.66 as registered. Every change also crosses the switch from ICD-9 to ICD-10.
- **Kazakhstan's cause-of-death statistics shifted twice in ways that the cause groups cannot absorb** (found after the results, post hoc; the OECD described both steps in 2018, and Nazarbayev University researchers the rise of G93 in 2025). Between 2008 and 2012 the share of registered deaths coded to circulatory diseases fell from 50.3% to 30.2%, while ill-defined causes rose from 5.5% to 22.2%. The rise in ill-defined causes is at ages 75 and over, where circulatory deaths fell from 31,730 to 10,075 and ill-defined deaths rose from 5,418 to 28,481. In 2013, when the data change from a condensed list to detailed codes, ill-defined causes dropped to 6.6% and respiratory diseases, digestive diseases, diabetes and the residual group stepped up. From 2013 to 2024 deaths coded G93 (other disorders of brain) rose from 1.6% to 14.1% of all deaths, and the circulatory share fell further to 22.2%. *Caveat:* the data show the shifts and cannot show which deaths moved or why. No deaths were regrouped, and Kazakhstan's changes in eight cause groups are treated as unreliable.
- **Uzbekistan has no death under the COVID-19 codes and many deaths under B34.2, which points to COVID-19 deaths coded there (post hoc).** It has no death under U07.1 or U07.2 in 2020-2024, and 5,814 deaths under B34.2 (coronavirus infection, unspecified site) in 2020, 3,866 in 2021 and 806 in 2022, against at most 6 under all of B34 in 2019. The cause groups count these deaths as infectious disease. Kazakhstan has 1,535 deaths under B34.2 in 2020 beside 3,194 under the COVID-19 codes. *Caveat:* B34.2 holds 5,814 of the 37,084 additional deaths registered in 2020 compared with 2019, so these counts show where some COVID-19 deaths were coded and are no estimate of their number. The B34.2 counts come from the lists of most frequent codes in the stored answers, and the groups were left as registered, so Uzbekistan's COVID-19 group is empty and its infectious group in 2020-2024 includes these deaths.
- **All five countries had higher all-cause death rates than the WHO European Region in every period examined.** The ratio to the regional rate was higher in the last five years before the pandemic than in 1991-1995 in Kazakhstan (1.32 in 1991-1995 and 1.46 in 2015-2019), Kyrgyzstan (1.31 and 1.40) and Uzbekistan (1.19 and 1.31). In Uzbekistan registration completeness against the UN's estimate fell between the two periods (from 0.87 to 0.82), so by the UN-based benchmark the gap to the Region widened (post hoc). Kazakhstan's ratio of 1.61 for 2018-2022, the latest five years in WHO/Europe's database, reflects the pandemic years 2020-2021 (1.87); in 2022 it was 1.42. *Caveat:* these rates rest on the same registered deaths, and WHO/Europe warns that under-registration may bias them in Central Asia. A rise in completeness raises the ratio without any change in mortality. In Kyrgyzstan completeness against the UN's estimate also fell, from 0.82 to 0.78, while the GBD benchmark rose between 1991-1995 and 2019-2023 by a factor of 1.13, against 1.07 for the ratio, so nothing is concluded about Kyrgyzstan's gap (post hoc). In Kazakhstan completeness rose by the same factor of 1.10 as the ratio (from 0.90 to 0.99), so nothing is concluded about its gap, and Tajikistan's ratio rose by a factor of 1.17 while its completeness rose by a factor of 1.15, with two years of data in its later period. Kazakhstan, Kyrgyzstan and Tajikistan are left out of the statement that the gap widened. Turkmenistan's series ends in 2013.
- **Registered deaths and GBD 2023 agree on the total for three countries and disagree on many causes.** All-cause YLL from registered deaths are 1.02, 0.99 and 0.98 of GBD's estimates for the latest windows of Kazakhstan, Kyrgyzstan and Turkmenistan, and 0.66 and 0.75 for Tajikistan and Uzbekistan. By cause group, 49 of the 134 comparisons differ by more than the threshold fixed in the plan, and the rank correlation between the two rankings of causes runs from 0.67 to 0.96. *Caveat:* the comparison shows where the two sources part and leaves open which of them is closer to the true burden. The two benchmarks of missing deaths disagree for Kyrgyzstan's latest window (0.77 by the UN's estimate and 0.99 by GBD's) and for Uzbekistan's (0.86 and 0.75, both over 2020-2023).
- **The ranking of causes hardly depends on the life table, and the comparison of levels between countries depends on years and completeness.** With GBD's reference life table in place of WHO's, the ranking of cause groups keeps a rank correlation of at least 0.993. *Caveat:* the order of the countries by all-cause YLL rate changes between the four versions of the comparison (the latest windows and the same years for all, each as registered and divided by completeness; post hoc). Turkmenistan is first in three of the four, and the two reversals among Kazakhstan, Turkmenistan and Uzbekistan are differences of 1.5% and 1.6%, so this write-up reports the versions and gives no single ranking. In Turkmenistan, spreading ill-defined deaths over the disease groups turns the fall in cerebrovascular YLL into a rise.

## Why this question

Most international summaries of mortality in Central Asia come from modelled estimates such as GBD, which correct the registered data for missing deaths and for causes that cannot be used. This analysis starts from the deaths that the five countries registered and reported to WHO. That shows what the death registers say about the causes of premature death, and it shows, cause by cause and year by year, where the registers cannot be taken at face value. Both matter for anyone who plans health services from national statistics.

## Data and methods

- **Registered deaths** by cause, sex and age come from the raw files of the WHO Mortality Database, read through `who-europe-mcp` (`get_deaths_by_age`). From 1991 on, the database holds every year up to each country's last one except 2006-2015 for Tajikistan and 2006-2008 for Uzbekistan, and it holds no year after 2015 for Turkmenistan. The analysis does not fill these gaps.
- **Stored answers.** Every answer of the server is stored with its retrieval time, and [data/manifest.csv](data/manifest.csv) lists all 33,381 of them with the SHA-256 of the stored file, the tool, the fields that identify the call and the SHA-256 of its arguments. The answers themselves stay out of the repository under the WHO Mortality Database terms, and the scripts rebuild them from WHO's files. Earlier versions of the manifest also held the deaths by age that were passed to the tool in the 15,408 YLL calls, and those versions remain in the repository's history (see "What the records show and do not show").
- **Cause groups.** 19 broad groups that add up to all causes are defined for each cause list the countries used: the ICD-9 Basic Tabulation List, the ICD-9 list of some former USSR countries, the condensed ICD-10 list 101 and detailed ICD-10 codes (plan section 4.1 and amendment 1).
- **Years of life lost** multiply the deaths in each age group by the WHO Global Health Estimates standard loss function (WHO methods and data sources for global burden of disease estimates 2000-2023, Table 2.1), without discounting or age weights, through the server's `compute_years_of_life_lost`. Deaths of unspecified age are spread over the age groups in proportion to deaths of known age.
- **Population and estimated deaths** come from the UN World Population Prospects 2024. Registration completeness is registered deaths divided by WPP's estimated deaths for the same country, sex and years.
- **Age standardisation** uses the 1976 European standard population, the one WHO/Europe uses for its age-standardised death rates. WHO/Europe's metadata do not name the year, so the analysis recomputed WHO/Europe's all-cause rates for 130 country-years with both standards and kept the one that lands close: the median absolute difference is 3.4% with the 1976 standard and 71.2% with the 2013 standard (`scripts/check_standard_population.py`).
- **Windows.** The early window is 1991-1995. The latest window is the last five years with data for each country: Kazakhstan 2020-2024, Kyrgyzstan 2019-2023, Tajikistan 2018-2022, Turkmenistan 2011-2015 and Uzbekistan 2020-2024. Turkmenistan's latest window therefore ends 7 to 9 years before the others.
- **Rules fixed in advance** (plan section 6): rates are used to compare levels only where registration completeness is 0.80 or more; cause shares and ranks are always reported, with a caveat; a window with ill-defined causes at 20% or more of deaths would lose its detailed ranking, and no window reached that share.
- **Comparisons.** WHO/Europe's own age-standardised death rates from the European mortality database (HFA-MDB) give the regional comparison. The GBD comparison recomputes the registered-death YLL with the GBD 2023 reference life table, so that both sides value a death in the same way, and matches 14 of the 19 groups to GBD causes in a mapping fixed before the comparison was run (amendment 5).
- **Added after the two reviews.** Amendments 7 and 8 list the tables that the two revisions added, all built from the stored answers without a new call to the server. Tables named `posthoc_*` answer questions raised after the results were known, and the text marks them as post hoc. Three analyses that the plan had registered were left out of the first version and are reported since the first revision: the detailed ranking, the results by sex and the count of large disagreements with GBD.

## How far the registered data can be trusted

![Registration completeness by year](figures/fig1_completeness.png)

Kazakhstan registers about as many deaths as the UN estimates (0.97 in its latest window), Turkmenistan and Uzbekistan register 0.84 and 0.85, and Kyrgyzstan and Tajikistan fall below the 0.80 threshold. Kyrgyzstan's ratio has fallen from 0.90 in 2008 to 0.75 in 2023; in 2019 it registered 33,295 deaths against 43,058 estimated by WPP. Tajikistan was already low in the early window (0.64). For women in Turkmenistan's latest window the ratio is 0.79, below the threshold, so Turkmenistan's levels are compared for both sexes and for men only. The UN's estimated deaths are themselves modelled, so the ratio is the distance between the register and the UN's model and carries that model's uncertainty.

GBD gives a second benchmark, which the plan did not use for its rule (post hoc). The table sets the two side by side over the years of the GBD comparison. For Kazakhstan and Uzbekistan these are 2020-2023, one year short of their latest windows, so Uzbekistan's first benchmark is 0.86 in this table and 0.85 over 2020-2024.

| Country | Window | Years compared | Registered deaths / UN estimate | Registered YLL / GBD YLL | Same side of 0.80 |
| --- | --- | --- | --- | --- | --- |
| Kazakhstan | early | 1991-1995 | 0.90 | 0.98 | yes |
| Kyrgyzstan | early | 1991-1995 | 0.82 | 0.87 | yes |
| Tajikistan | early | 1991-1995 | 0.64 | 0.77 | yes |
| Turkmenistan | early | 1991-1995 | 0.95 | 1.01 | yes |
| Uzbekistan | early | 1991-1995 | 0.87 | 0.96 | yes |
| Kazakhstan | latest | 2020-2023 | 0.97 | 1.02 | yes |
| Kyrgyzstan | latest | 2019-2023 | 0.77 | 0.99 | no |
| Tajikistan | latest | 2018-2022 | 0.72 | 0.66 | yes |
| Turkmenistan | latest | 2011-2015 | 0.84 | 0.98 | yes |
| Uzbekistan | latest | 2020-2023 | 0.86 | 0.75 | no |

Source: Institute for Health Metrics and Evaluation. Used with permission. All rights reserved.

The two benchmarks fall on the same side of 0.80 in 8 of the 10 country-windows. They disagree for Kyrgyzstan's latest window, where registered deaths are 0.77 of the UN's estimate while registered YLL are 0.99 of GBD's, and for Uzbekistan's latest window, where the figures are 0.86 and 0.75. The first benchmark counts deaths and the second weighs each death by age, and each rests on its own model, so this analysis does not choose between them. Kazakhstan and Turkmenistan pass both benchmarks in both windows, so their falls in the YLL rate hold under either. Uzbekistan's fall holds under the UN-based rule only. Kyrgyzstan's rates would be comparable under the GBD benchmark and are left out under the registered rule, and Tajikistan fails both in both windows.

![Share of deaths with ill-defined causes by year](figures/fig2_ill_defined.png)

Deaths with ill-defined causes (ICD-10 R00-R99 and their equivalents in the older lists) reach 11.6% of registered deaths in Tajikistan's latest window and 13.5% in Turkmenistan's, so cause shares for these two windows carry a caveat. Kazakhstan's latest window sits just below the 10% caveat line at 9.8%, and its yearly share peaked at 22.2% in 2012, above the 20% line that the plan applies to windows. Deaths of unspecified age are at most 0.2% of deaths in any window and do not affect the results.

### Kazakhstan: two shifts in the shares of the cause groups

![Kazakhstan: circulatory, ill-defined and nervous system deaths](figures/fig3_kazakhstan_coding.png)

Kazakhstan shows changes that the registered plan did not foresee. They were found after the YLL were computed (amendment 4), the reading below was corrected after the first review (amendment 7), and the ages of death were added after the second (amendment 8), so all of it is post hoc. Figure 3 shows the shares of registered deaths by year, and two steps can be told apart. The table gives the deaths below age 75 and from age 75 in the groups that move, for the three years around the steps (`posthoc_kazakhstan_by_age.csv`).

| Cause group | Under 75, 2008 | Under 75, 2012 | Under 75, 2013 | 75 and over, 2008 | 75 and over, 2012 | 75 and over, 2013 |
| --- | --- | --- | --- | --- | --- | --- |
| Circulatory disease | 44,950 | 33,000 | 26,008 | 31,730 | 10,075 | 15,642 |
| Ill-defined causes | 2,861 | 3,250 | 2,689 | 5,418 | 28,481 | 6,278 |
| Respiratory diseases | 5,897 | 8,008 | 8,514 | 1,837 | 1,599 | 7,577 |
| Digestive diseases | 6,756 | 9,028 | 9,735 | 752 | 896 | 3,835 |
| Diabetes and other endocrine diseases | 1,021 | 1,108 | 1,340 | 265 | 223 | 938 |
| Residual group | 3,149 | 5,333 | 6,639 | 327 | 1,226 | 7,700 |
| All causes | 108,135 | 96,903 | 90,325 | 44,131 | 45,821 | 45,787 |

In the first step, which was progressive, the circulatory share falls and ill-defined causes rise. Circulatory diseases held 51.1% of registered deaths in 2004 and 50.3% in 2008, then 46.4% in 2009, 45.2% in 2010, 35.6% in 2011 and 30.2% in 2012. That fall of 20.1 percentage points in four years is most of the 28.9 points lost between 2004 and 2024. Over the same four years ill-defined causes rose from 5.5% of deaths in 2008 to 9.0%, 11.3%, 19.3% and 22.2%, with the steepest change of both from 2010 to 2011 (post hoc), and nervous system codes rose only from 0.9% to 2.9%. Nearly all of the rise in ill-defined causes and about two thirds of the circulatory fall are at ages 75 and over: there, circulatory deaths fell from 31,730 in 2008 to 10,075 in 2012 while ill-defined deaths rose from 5,418 to 28,481, and deaths from all causes at these ages changed little (44,131 and 45,821). In 2012 ill-defined deaths jump from 576 at ages 70-74 to 7,540 at ages 75-79.

The second step is abrupt and comes with the change of cause list. Until 2012 Kazakhstan's data use the condensed list 101, and from 2013 they use detailed ICD-10 codes. Between 2012 and 2013 ill-defined causes dropped from 22.2% to 6.6% of deaths, while respiratory diseases went from 6.7% to 11.8%, digestive diseases from 6.9% to 10.0%, diabetes from 0.8% to 1.5% and the residual group of all other diseases from 4.6% to 10.5%. At ages 75 and over, ill-defined deaths fell by 22,203 from 2012 to 2013, while respiratory deaths rose by 5,978, digestive deaths by 2,939, deaths from diabetes and other endocrine diseases by 715 and the residual group by 6,474. The circulatory share hardly changed in total (30.2% in 2012 and 30.6% in 2013), and this hides two opposite steps by age: circulatory deaths at ages 75 and over rose from 10,075 to 15,642, and circulatory deaths below age 75 fell from 33,000 to 26,008.

After the second step a slower change follows. From 2013 to 2024 the share coded G93, other disorders of brain, grew from 1.6% to 14.1% (18,760 deaths in 2024), all nervous system codes reached 19.1%, and the circulatory share fell further to 22.2%. In the other four countries nervous system codes stay at or below 3.5% of deaths in every ICD-10 year, apart from Uzbekistan in 2022 (5.0%).

The table by age supports three movements. First, between 2008 and 2012 circulatory deaths at ages 75 and over fell by 21,655 and ill-defined deaths at these ages rose by 23,063, with a boundary at age 75 in 2012. Second, between 2012 and 2013 ill-defined deaths at these ages fell by 22,203, and circulatory disease, respiratory diseases, digestive diseases, endocrine diseases and the residual group together rose by 21,673, of which circulatory disease took 5,567. Third, circulatory deaths below age 75 fell in both steps, from 44,950 in 2008 to 33,000 in 2012 and 26,008 in 2013, while ill-defined deaths below age 75 stayed between 2,689 and 3,250. This write-up reads the two steps as changes in certification or coding, because the causes change over four years in the first step and from one year to the next in the second, both at one age boundary, while the number of deaths at ages 75 and over stays level. The data show the movements and cannot show which deaths moved, and they do not say what changed in certification or coding. No deaths were therefore moved between groups, and Kazakhstan's changes between the windows are treated as unreliable for the three circulatory groups, the residual group, ill-defined causes, respiratory diseases, digestive diseases and diabetes.

Both steps were described before this analysis. The OECD's review of Kazakhstan's health system, published in 2018, reports that the standardised death rate of ill-defined causes more than quadrupled between 2006 and 2012 and dropped in 2013, sets the fall in cardiovascular deaths that began in 2007 beside that rise, and concludes that the method of classifying causes must have changed between 2012 and 2013, after which the rates of nervous system and genitourinary diseases rose to levels not seen elsewhere in the region (Box 1.2 of the review). This analysis found the steps without knowing that source and cites it since amendment 9.

The rise of G93 has been described from Kazakhstan's own records. Aimyshev and colleagues analysed about a million death records from the Unified National Electronic Health System for 2014-2022 and grouped G93.4, G93.6 and G93.8 into a category of other disorders of the brain, which rose from 13th place among causes of death in 2014 to first in 2020 and 2022; they discuss it as a possible catch-all diagnosis that may hide cardiovascular and cerebrovascular deaths. Akhmedullin and colleagues, using the same records, report that cerebrovascular disease made up 40.39% of cardiovascular deaths in 2014 and 33.38% in 2022. Discussing the fall in cardiovascular mortality that they find for 2022, they write that "coding drift may have contributed to the observed decrease", and they add that part of the apparent decline in stroke and cardiovascular mortality may come from changes in coding. Next to these three sources, this analysis adds the ages at which the counts move in the two steps, the continuation of the series to 2024, and the comparison with the four neighbouring countries through their latest years, none of which shows a rise in nervous system codes of this size.

### Deaths under B34.2 beside the COVID-19 codes

The COVID-19 group of this analysis holds U07.1 and U07.2, the emergency codes that WHO activated for confirmed and for clinically diagnosed COVID-19. After the first review, the stored answers were searched for B34.2, the ICD-10 code for coronavirus infection of unspecified site, which WHO's ICD-10 lists among the exclusions of U07.1 and of U07.2 and which belongs to the infectious and parasitic group (post hoc).

| Year | Kazakhstan: U07.1 and U07.2 | Kazakhstan: B34.2 | Kyrgyzstan: U07.1 and U07.2 | Kyrgyzstan: B34.2 | Uzbekistan: U07.1 and U07.2 | Uzbekistan: B34.2 |
| --- | --- | --- | --- | --- | --- | --- |
| 2019 | 0 | at most 14 | 0 | at most 1 | 0 | at most 6 (B34) |
| 2020 | 3,194 | 1,535 | 2,448 | at most 1 | 0 | 5,814 |
| 2021 | 14,802 | 5 | 2,960 | 0 | 0 | 3,866 |
| 2022 | 1,022 | at most 3 | 506 | at most 1 | 0 | 806 |
| 2023 | 27 | at most 3 | 21 | at most 1 | 0 | 104 |
| 2024 | 0 | at most 2 | no data | no data | 0 | 9 |

Uzbekistan has no death under the COVID-19 codes in any year, and its B34.2 deaths rise from at most 6 under the three-character code B34 in 2019 to 5,814 in 2020, which points to COVID-19 deaths coded under B34.2. Over 2020-2024 they add up to 10,599 deaths, 56% of the deaths in Uzbekistan's infectious and parasitic group. Uzbekistan registered 37,084 more deaths from all causes in 2020 than in 2019, and B34.2 holds 5,814 of these additional deaths. The B34.2 counts therefore show where some COVID-19 deaths were coded, and they are no estimate of how many people died of COVID-19. Kazakhstan has 1,535 deaths under B34.2 in 2020, beside the COVID-19 codes, and at most 14 in any other year from 2019. Kyrgyzstan registered all of its COVID-19 deaths under U07.2, the code for COVID-19 that is diagnosed without laboratory confirmation. Tajikistan, whose data have three-character codes, has no death under U07 and none under B34 in 2019-2022. The counts for B34.2 come from the most frequent codes that each stored answer lists, at most 20 codes per answer, so a year in which the code is not listed has an upper bound and no exact count. The stored answers hold no B34.2 deaths by age, so the cause groups stay as registered: Uzbekistan's COVID-19 group is empty, and its infectious group in 2020-2024 includes these deaths.

### Registered perinatal deaths and the definition of a live birth

Registered perinatal deaths rise steeply at several points of the series: in Kazakhstan from 2,187 in 2007 to 4,541 in 2008, in Kyrgyzstan from 982 in 2003 to 1,642 in 2004, in Turkmenistan year by year from 310 in 2006 to 1,555 in 2015, and in Uzbekistan from 3,291 in 2013 to 4,971 in 2015. Kazakhstan's Bureau of National Statistics states that its definitions of live birth and stillbirth follow WHO's recommendations from 1 January 2008, and Kyrgyzstan's National Statistical Committee states that the country adopted WHO's criteria for live births in 2004. Both dates match the jumps in these two countries, which makes a wider registration of early deaths the likely reason. For Turkmenistan and Uzbekistan no such statement was found, and a change of this kind is one possible explanation. Nothing is therefore concluded about perinatal risk from the changes in perinatal YLL between the windows in these countries.

## What costs the most years of life

![Share of YLL by cause group, early and latest window](figures/fig4_yll_shares.png)

Figure 4 joins the 19 groups of the analysis into broader rows: Circulatory is ischaemic heart disease, cerebrovascular disease and other circulatory diseases together, Injuries is the four external groups, the third joined row is maternal, perinatal and congenital conditions, and All other is diabetes, other endocrine diseases and the residual group. The text below uses the 19 groups and joins only the three circulatory ones (`posthoc_shares_circulatory_combined.csv`).

With circulatory disease as one group, respiratory diseases took the largest share of YLL in 1991-1995 in Tajikistan (26.4%), Turkmenistan (27.8%) and Uzbekistan (27.7%), and circulatory disease in Kazakhstan (30.9%) and Kyrgyzstan (24.4%, just ahead of respiratory diseases at 22.1%). Infectious and parasitic diseases added 22.1% in Tajikistan, 15.4% in Turkmenistan and 9.9% in Uzbekistan. In the latest windows circulatory disease comes first in every country: 21.5% in Kazakhstan, 34.2% in Kyrgyzstan, 36.1% in Tajikistan, 30.1% in Turkmenistan and 46.2% in Uzbekistan. The group in second place differs: the residual group in Kazakhstan (17.0%), perinatal conditions in Kyrgyzstan (13.8%) and Tajikistan (9.6%), ill-defined causes in Turkmenistan (13.2%) and respiratory diseases in Uzbekistan (8.9%).

Ranked one by one, the 19 groups give a different first place, because circulatory disease is then split in three. In 1991-1995 respiratory diseases are the largest single group in four of the five countries, and ischaemic heart disease is the largest in Kazakhstan (15.8%). In the latest windows the first place goes to ischaemic heart disease in Kyrgyzstan (19.3%), to other circulatory diseases in Tajikistan (14.4%) and Uzbekistan (21.9%, with ischaemic heart disease next at 19.0%), to ill-defined causes in Turkmenistan (13.2%, just ahead of ischaemic heart disease at 13.0%) and to the residual group in Kazakhstan, which reflects the shifts described above. These first places say as much about how the groups are cut as about the causes themselves.

The plan also registered a detailed ranking by the categories of the ICD-10 Mortality Tabulation List 1 for the latest windows, which the first version of this write-up left out. It is given here by registered deaths, because YLL were computed for the broad groups only (`list1_ranking.csv`).

| Country and window | First | Second | Third | Fourth |
| --- | --- | --- | --- | --- |
| Kazakhstan, 2020-2024 | remainder of nervous system diseases (G04-G25,G31-G98), 17.4% | ill-defined causes (R00-R99), 9.8% | ischaemic heart diseases (I20-I25), 7.8% | cerebrovascular diseases (I60-I69), 7.3% |
| Kyrgyzstan, 2019-2023 | ischaemic heart diseases (I20-I25), 32.8% | cerebrovascular diseases (I60-I69), 11.5% | perinatal conditions (P00-P96), 5.0% | diseases of the liver (K70-K76), 4.3% |
| Tajikistan, 2018-2022 | ischaemic heart diseases (I20-I25), 14.9% | cerebrovascular diseases (I60-I69), 12.4% | ill-defined causes (R00-R99), 11.6% | hypertensive diseases (I10-I13), 11.2% |
| Turkmenistan, 2011-2015 | ischaemic heart diseases (I20-I25), 22.0% | ill-defined causes (R00-R99), 13.5% | cerebrovascular diseases (I60-I69), 12.5% | hypertensive diseases (I10-I13), 8.7% |
| Uzbekistan, 2020-2024 | ischaemic heart diseases (I20-I25), 25.9% | hypertensive diseases (I10-I13), 13.6% | other heart diseases (I26-I51), 10.0% | cerebrovascular diseases (I60-I69), 6.7% |

In Kazakhstan the first category is the remainder of the nervous system chapter, which holds G93, followed by ill-defined causes. Ischaemic heart diseases come first in the other four countries. Hypertensive diseases are second in Uzbekistan and fourth in Tajikistan and Turkmenistan, and ill-defined causes are second in Turkmenistan and third in Tajikistan. The short names in the table are the author's; WHO's names of the categories are in Table 8 of the documentation of the WHO Mortality Database.

### Change between the windows

For the three countries whose rates can be compared over time, the age-standardised YLL rate of infectious and parasitic diseases in the latest window was 0.22 of its 1991-1995 value in Kazakhstan, 0.21 in Turkmenistan and 0.26 in Uzbekistan, where the latest figure includes the B34.2 deaths and the pre-pandemic window gives 0.22. Respiratory diseases fell to 0.26 of their early rate in Turkmenistan and 0.26 in Uzbekistan, and neoplasms to 0.41 in Kazakhstan, 0.64 in Turkmenistan and 0.62 in Uzbekistan. Every early window uses ICD-9 and every latest window ICD-10, so nothing is concluded from small changes in a group.

Several larger changes are more likely to come from coding than from disease, and they are reported here as changes in the registered figures only. In Uzbekistan ischaemic heart disease stands at 0.55 of its early rate and other circulatory diseases at 2.48 times theirs; the two together stand at 0.93, so the fall of one and the rise of the other nearly cancel, and all circulatory disease together stands at 0.76. Hypertensive heart disease (I11) is the largest category of other circulatory deaths in Uzbekistan in every ICD-10 year (post hoc, `posthoc_uzbekistan_i11.csv`). Over these years its share of the group was highest in 2013 and lowest in 2022, falling from 58% to 32%, and it was 37% in 2024, the last year with data (post hoc). This write-up reads the pattern as a change in certification that assigns more deaths to other circulatory codes; the data cannot show which deaths would earlier have been certified under other causes. Turkmenistan's circulatory disease together stands at 0.69 of its early rate, and this figure depends on what its ill-defined deaths were (see the sensitivity analyses). Kazakhstan's figures for circulatory disease (0.36), diabetes (1.92), digestive diseases (1.52) and respiratory diseases (0.66) all belong to groups that changed level with the two shifts: the rise in digestive diseases coincides with the step of 2013 (6.9% of registered deaths in 2012 and 10.0% in 2013), and diabetes rises from 0.8% to 1.5% at the step and goes on rising in every year to 2019 (3.6%). Perinatal conditions in Turkmenistan (1.33) follow the rise in registered perinatal deaths described above.

A registered death cost 52.5 years of life on average in Tajikistan in 1991-1995 and 33.1 in 2018-2022. With completeness of 0.64 and 0.72 in the two windows, this fall can come from which deaths are registered as well as from the ages at which people die, so nothing is concluded about a shift of deaths to older ages.

### Men and women

The plan asked for every measure by sex, and the first version reported both sexes only (`results_by_sex.csv`).

| Country | Window | Completeness, men | Completeness, women | YLL rate, men | YLL rate, women | Men to women | Largest group, men | Largest group, women |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Kazakhstan | 1991-1995 | 0.920 | 0.880 | 57,380 | 27,721 | 2.07 | circulatory disease, 27.0% | circulatory disease, 37.2% |
| Kazakhstan | 2020-2024 | 0.982 | 0.950 | 36,237 | 17,224 | 2.10 | circulatory disease, 22.6% | all other diseases (residual group), 21.3% |
| Kyrgyzstan | 1991-1995 | 0.821 | 0.810 | 53,119 | 27,694 | 1.92 | circulatory disease, 22.2% | circulatory disease, 27.7% |
| Kyrgyzstan | 2019-2023 | 0.744 | 0.798 | 30,534 | 17,652 | 1.73 | circulatory disease, 33.4% | circulatory disease, 35.3% |
| Tajikistan | 1991-1995 | 0.622 | 0.655 | 49,384 | 31,331 | 1.58 | respiratory diseases, 24.5% | respiratory diseases, 28.9% |
| Tajikistan | 2018-2022 | 0.749 | 0.680 | 28,724 | 17,502 | 1.64 | circulatory disease, 36.4% | circulatory disease, 35.6% |
| Turkmenistan | 1991-1995 | 0.949 | 0.951 | 56,001 | 36,249 | 1.54 | respiratory diseases, 27.3% | respiratory diseases, 28.5% |
| Turkmenistan | 2011-2015 | 0.888 | 0.793 | 39,752 | 22,176 | 1.79 | circulatory disease, 29.0% | circulatory disease, 31.7% |
| Uzbekistan | 1991-1995 | 0.830 | 0.907 | 44,693 | 31,316 | 1.43 | respiratory diseases, 27.1% | respiratory diseases, 28.6% |
| Uzbekistan | 2020-2024 | 0.808 | 0.890 | 27,438 | 19,185 | 1.43 | circulatory disease, 46.1% | circulatory disease, 46.3% |

Men's age-standardised YLL rate is 1.43 to 2.10 times women's across the ten country-windows, highest in Kazakhstan; where completeness differs between the sexes, as in Tajikistan and Turkmenistan, part of that ratio is a difference in registration. Circulatory disease leads for both sexes in every latest window except for women in Kazakhstan, where the residual group that holds G93 comes first. Completeness differs by sex: Turkmenistan's latest window is below the rule for women (0.79) and above it for men (0.89), so its levels for women are left out of the comparisons.

## Between the countries

Three latest windows meet the completeness rule. The age-standardised YLL rate is 29,686 per 100,000 in Turkmenistan in 2011-2015, and 25,471 in Kazakhstan and 22,612 in Uzbekistan in 2020-2024. The first version of this write-up ranked the three in that order. Two post hoc checks repeat the comparison on the same years for every country, 2011-2015, and with each rate divided by registration completeness, which assumes that unregistered deaths resemble registered ones. Together with the comparison as registered they give four versions (`posthoc_between_sensitivity.csv`). Kyrgyzstan also meets the completeness rule on these years (0.83), and Tajikistan has no data for them.

| Version | Kazakhstan | Kyrgyzstan | Turkmenistan | Uzbekistan |
| --- | --- | --- | --- | --- |
| Latest windows, as registered | 25,471 | below the rule | 29,686 | 22,612 |
| Latest windows, divided by completeness | 26,331 | below the rule | 35,198 | 26,756 |
| Same years, 2011-2015, as registered | 30,122 | 29,000\* | 29,686 | 24,048 |
| Same years, 2011-2015, divided by completeness | 30,523 | 35,087\* | 35,198 | 29,591 |

An asterisk marks a value that amendment 11 corrected.

The four versions give three different orders of Kazakhstan, Turkmenistan and Uzbekistan. Turkmenistan is first in three of the four. On the same years as registered, Kazakhstan (30,122) stands ahead of Turkmenistan (29,686) by 1.5%, and after the division Turkmenistan leads again (35,198 against 30,523). In the latest windows the division puts Uzbekistan (26,756) ahead of Kazakhstan (26,331) by 1.6%. These are the two reversals among Kazakhstan, Turkmenistan and Uzbekistan. Kyrgyzstan's rate on 2011-2015 (29,000, and 35,087 after the division, both corrected by amendment 11) is third of the four as registered and second after the division. The first revision of this write-up said that Turkmenistan's lead came from comparing different periods; the table shows that the lead holds in three versions and that the fourth turns on a difference of 1.5%. The write-up reports the four versions and gives no single ranking of the all-cause level.

Some contrasts by cause are the same in all four versions. Among Kazakhstan, Turkmenistan and Uzbekistan, Kazakhstan has the highest rate for transport injuries in all four versions (662 per 100,000 in its latest window, against 439 in Uzbekistan and 154 in Turkmenistan). The statement is limited to these three countries, because on 2011-2015 Kyrgyzstan's transport rate is slightly above Kazakhstan's as registered (923 against 916) and further above it after the division (1,117 against 928). Kazakhstan has the highest rate for suicide in every version, Kyrgyzstan included (472 in its latest window, against 328 in Uzbekistan and 115 in Turkmenistan). Kazakhstan has the lowest rate of ischaemic heart disease in every version (1,851, against 6,296 in Turkmenistan and 5,323 in Uzbekistan), a figure that the shifts in Kazakhstan's cause groups are likely to lower. Uzbekistan has the highest rate of other circulatory diseases in every version (5,989, against 3,586 in Turkmenistan and 2,087 in Kazakhstan), which fits the weight of other circulatory codes in its certificates.

## Against the WHO European Region

![Age-standardised death rates as a ratio to the WHO European Region](figures/fig5_sdr_ratio.png)

WHO/Europe computes age-standardised death rates from the deaths and populations that countries report, and its note on the all-cause rate warns that rates for some countries may be biased by under-registration of deaths, particularly in the central Asian republics. The ratios below inherit that caveat: where deaths are missing, the true gap to the Region is likely to be wider than the one shown, and a rise in completeness raises the ratio without any change in mortality. The table gives each ratio with the registration completeness of the same years in brackets (`posthoc_sdr_all_cause_periods.csv`; the split by period is post hoc).

| Country | 1991-1995 | 2015-2019 | 2020-2021 | 2022 | Latest window of the plan |
| --- | --- | --- | --- | --- | --- |
| Kazakhstan | 1.32 (0.90) | 1.46 (0.99) | 1.87 (0.96) | 1.42 (0.95) | 1.61 (0.97), 2018-2022 |
| Kyrgyzstan | 1.31 (0.82) | 1.40 (0.78) | 1.64 (0.78) | 1.37 (0.76) | 1.48 (0.77), 2018-2022 |
| Tajikistan | 1.17 (0.64) | 1.37 (0.73), 2016-2017 | no data | no data | 1.37 (0.73), 2016-2017 |
| Turkmenistan | 1.44 (0.95) | no data | no data | no data | 1.39 (0.84), 2009-2013 |
| Uzbekistan | 1.19 (0.87) | 1.31 (0.82) | no data | no data | 1.31 (0.82), 2015-2019 |

Every ratio in the table is above 1, so all five countries had higher all-cause death rates than the Region in each period. The plan's comparison takes the last five years that the database holds for each country, which are 2018-2022 for Kazakhstan and Kyrgyzstan and therefore include the pandemic. For these two countries the ratio of 2015-2019 is the better guide to the level before the pandemic: 1.46 for Kazakhstan and 1.40 for Kyrgyzstan, against 1.32 and 1.31 in 1991-1995. In 2020-2021 the ratios rose to 1.87 and 1.64, and in 2022 they were 1.42 and 1.37.

Whether a higher ratio means a wider gap depends on completeness, because a rise in completeness raises the ratio in proportion. Uzbekistan's ratio rose from 1.19 to 1.31 in 2015-2019 while its completeness against the UN's estimate fell from 0.87 to 0.82, so by the UN-based benchmark the gap to the Region widened (post hoc). The GBD benchmark also fell, from 0.96 in 1991-1995 to 0.75 in 2020-2023, years that the ratio does not cover and that include the pandemic, for which GBD has YLL from COVID-19 while Uzbekistan registered no death under the COVID-19 codes. Kyrgyzstan's ratio rose while its completeness against the UN's estimate fell from 0.82 to 0.78, and its GBD benchmark rose from 0.87 in 1991-1995 to 0.99 in 2019-2023, by a factor of 1.13 against 1.07 for the ratio, so nothing is concluded about Kyrgyzstan's gap (post hoc). In Kazakhstan the ratio rose by a factor of 1.10 and completeness rose by the same factor, from 0.90 to 0.99: the ratio divided by completeness is 1.47 in both periods, so nothing is concluded about Kazakhstan's gap. Tajikistan's ratio rose from 1.17 to 1.37 in 2016-2017, a factor of 1.17, while its completeness rose by a factor of 1.15; its two years also fall short of the three-year rule (amendment 3), so nothing is concluded for Tajikistan either. Turkmenistan's ratio changed little between 1991-1995 (1.44) and 2009-2013 (1.39), while its completeness fell from 0.95 to 0.84, so missing deaths may hide a wider gap.

For circulatory diseases the latest ratios are 2.58 in Kyrgyzstan, 2.22 in Uzbekistan, 1.90 in Tajikistan and 1.84 in Turkmenistan, and only 1.07 in Kazakhstan, which matches the shifts in its cause groups. External causes put Kazakhstan at 1.81 times the regional rate and Tajikistan at 0.37; so low a rate for Tajikistan, together with its low completeness, may reflect injury deaths that are never registered. Deaths with ill-defined causes are 4.01 times the regional rate in Tajikistan, 2.91 in Turkmenistan and 2.75 in Kazakhstan, and 0.23 in Uzbekistan.

## Against the Global Burden of Disease Study 2023

![Registered-death YLL divided by GBD 2023 YLL](figures/fig6_gbd_ratio.png)

In figure 6 the COVID-19 row holds U07.1 and U07.2 only. A zero there means that no death was registered under these codes; Uzbekistan's deaths under B34.2 are described above and lie outside this row.

For all causes, the registered deaths give between 0.77 (Tajikistan) and 1.01 (Turkmenistan) of GBD's YLL in the early window, and in the latest windows 1.02 for Kazakhstan, 0.99 for Kyrgyzstan, 0.98 for Turkmenistan, 0.75 for Uzbekistan and 0.66 for Tajikistan. These ratios do not follow registration completeness in every country, as the table of the two benchmarks shows. The Spearman rank correlation between the two rankings of the compared cause groups runs from 0.67 (Tajikistan's latest window) to 0.96 across the ten country-windows.

The plan calls a ratio below 0.67 or above 1.5 a large disagreement. Of the 134 group comparisons that have a ratio, 49 are large disagreements, 37 of them below 0.67 and 12 above 1.5 (`gbd_disagreement_counts.csv`); Tajikistan's latest window has 10 and Uzbekistan's 9, against 1 in the early windows of Kazakhstan and Uzbekistan. Other circulatory diseases are 1.66 to 5.72 times GBD's figure in every country and window. GBD moves deaths whose codes it considers too unspecific to the causes it estimates behind them, and this group holds many such codes, so part of the gap is likely to come from that step; the exports do not show which codes GBD moved for these countries. Ischaemic heart disease in Kazakhstan's latest window is 0.47 of GBD's figure, in line with the same shifts. Registered COVID-19 deaths give 0.26 of GBD's YLL in Kazakhstan and 0.22 in Kyrgyzstan; Tajikistan and Uzbekistan registered no death under the COVID-19 codes, and Uzbekistan's deaths under B34.2 lie outside the compared group. Perinatal conditions in Tajikistan (0.37) and Uzbekistan (0.41) are far below GBD's estimates. The comparison shows where the two sources part and leaves open which of them is closer to the true burden.

Source: Institute for Health Metrics and Evaluation. Used with permission. All rights reserved.

## Sensitivity analyses

Three checks were fixed before they were run (amendment 6). Replacing the WHO loss function with GBD's reference life table hardly changes the ranking of cause groups (rank correlation with the main analysis at least 0.993). Replacing each latest window with pre-pandemic years (2015-2019, or 2016-2019 for Tajikistan, while Turkmenistan keeps 2011-2015) changes the ranking more (at least 0.864) and reverses one usable change for both sexes: suicide in Uzbekistan falls by 86 years per 100,000 in the main analysis and stays practically level (a rise of 0.2) when the pre-pandemic years are used, so the fall comes from the years 2020-2024. Spreading ill-defined deaths over the disease groups matters most where those deaths are common (rank correlation down to 0.642 for Turkmenistan's men): Turkmenistan's cerebrovascular YLL rate then rises by 144 per 100,000 instead of falling by 196, so its circulatory trend cannot be read without knowing what its ill-defined deaths were.

Two further checks were added after the first review and are post hoc: the between-country comparison on the same years and with rates divided by completeness, and the regional comparison split by period. Their results are reported in the two sections above. The first replaced the ranking of the first version with the four versions of the comparison. The second limited the statement that the gap to the Region widened to Kyrgyzstan and Uzbekistan, and since amendment 12, which sets the GBD benchmark beside the ratio, the statement is made for Uzbekistan by the UN-based benchmark.

## Limitations

- The analysis counts registered deaths. Where registration is incomplete, as in Kyrgyzstan's and Tajikistan's latest windows, rates are too low and are left out of the comparisons, and missing deaths may differ by cause and by sex.
- Completeness is measured against the UN's modelled deaths, which carry their own uncertainty, and the GBD benchmark gives a different picture for Kyrgyzstan and Uzbekistan.
- Changes between the windows cross the switch from ICD-9 to ICD-10. In Kazakhstan they also cross two shifts in the shares of the cause groups, in Uzbekistan a shift towards other circulatory codes, and in several countries a likely or possible change in the registration of perinatal deaths, so only large changes outside these groups are read.
- COVID-19 deaths are counted under U07.1 and U07.2 only. Uzbekistan has no death under these codes, and its deaths under B34.2 stay in the infectious group. How many of its COVID-19 deaths were coded elsewhere cannot be read from these data.
- The latest windows cover different years, from 2011-2015 in Turkmenistan to 2020-2024 in Kazakhstan and Uzbekistan, and four of them include the COVID-19 pandemic. Tajikistan has no data for 2006-2015 and Uzbekistan none for 2006-2008.
- The detailed ranking is by registered deaths. A ranking of detailed causes by YLL, which the plan intended, was not computed.
- The plan also registered ratios to the Central Asian group CARINFONET and regional ratios for eleven further causes. Both are in `sdr_ratios.csv`, and this text does not discuss them.
- WPP's figures for 2024 are projections.
- Much of what this version reports was found or corrected after the results were known. Those parts are marked post hoc and listed in amendments 7 and 8 and in amendment 12. The headline that counts circulatory disease as one group is among them. The defect in the code that amendment 11 corrected was also found after the results (see the first paragraph).
- Both reviews of this write-up were made by an AI model (Claude) run as a separate reviewer at the author's request. No human expert has reviewed it yet.
- The analysis is descriptive: it makes no significance tests, causal claims or forecasts, and it does not fill missing years.

## What the records show and do not show

The plan promised a record of every call, of the version of the server and of every source file, and this section says which of these records exist.

- **Stored answers and their hashes.** [data/manifest.csv](data/manifest.csv) holds one row per stored answer with the SHA-256 of the stored file. Each stored file includes its retrieval times, so a new pull gives different hashes even when WHO's data are unchanged. The hashes show that the tables were built from the copies on the author's machine, and they cannot be reproduced by anyone else. What can be reproduced is the derived tables and the hashes of the arguments, since a new pull from unchanged WHO files should give the same deaths.
- **What the manifest contains.** For each call the manifest holds the fields that identify it (`query`) and the SHA-256 of its full arguments (`arguments_sha256`). The arguments of the 15,408 calls of `compute_years_of_life_lost` are the registered deaths by age for every cause group, country, year and sex, which are derived from the WHO Mortality Database. From 8 December 2026 to 21 December 2026 the manifest held these deaths as text, in a column `arguments`. The current version does not hold them (amendment 10). The earlier versions of the file remain in the repository's history, and anyone who has the history can read the deaths by age there.
- **What a rebuild can check.** The hash of the arguments holds no retrieval time. After a new pull, `scripts/check_manifest.py` compares every call with the committed manifest and lists the YLL calls to which other deaths by age were passed. On 21 December 2026 it found all 33,381 calls unchanged on the author's machine, where the answers are still stored. No new data were downloaded from WHO for that check. Later that day amendment 11 made 236 YLL calls again, and against the manifest as it stood before, the script listed these calls as changed and no other.
- **WHO's raw files.** The stored answers record the name, Last-Modified date, size and ETag of each of the 7 WHO files they were computed from, all dated 2 September 2026 (`data/derived/sources.csv`), and they record no checksum. [data/README.md](data/README.md) adds SHA-256 values computed on 9 December 2026 from the copies in the server's cache, whose sizes and download times match the stored answers.
- **Version of the server.** No stored answer records the version of `who-europe-mcp`. The repository pinned commit `ec5949b` of the server until its own commit `e48ebc9` (10:22 UTC on 8 December 2026) and `27571d0` afterwards. By the retrieval times in the manifest, the deaths, List 1 and SDR answers were stored before that change and the YLL and nervous system answers after it; the version installed at each moment is recorded nowhere.
- **Order of plan and results.** The plan was committed at 07:31 UTC on 8 December 2026, and the first stored answer was retrieved at 07:39 UTC. The server's cache had downloaded WHO's ICD-9 file at 07:20 UTC, before the plan's commit; the cache is shared with other uses of the server on the author's machine, and no record shows which calls were made in those minutes. The check that amendment 1 cites used calls that were not stored. The commits of amendments 5 and 6 precede the commits of their results by about two and three minutes. The commit history therefore supports the stated order and cannot prove it.
- **GBD files.** IHME's files are not in the repository. [docs/gbd-request.md](docs/gbd-request.md) gives the request settings and the checksums of the copies used.

## Reproduce it

```bash
git clone https://github.com/IskakovDamir/central-asia-yll
cd central-asia-yll
uv sync --extra test --extra figures       # installs the versions in uv.lock, with who-europe-mcp at the pinned commit
uv run pytest -q

# 1. Pull from WHO through who-europe-mcp (stores data/raw/ and rewrites data/manifest.csv with new hashes)
uv run python scripts/pull_deaths.py
uv run python scripts/check_groups.py
uv run python scripts/pull_list1.py
uv run python scripts/pull_sdr.py
uv run python scripts/pull_nervous.py

# 2. Tables that need no file from IHME
uv run python scripts/quality.py
uv run python scripts/check_standard_population.py
uv run python scripts/pull_yll.py
uv run python scripts/yll_tables.py who_ghe
uv run python scripts/nervous_table.py
uv run python scripts/sdr_ratios.py

# 3. Optional: the GBD steps, with the files described in docs/gbd-request.md
uv run python scripts/pull_yll.py --gbd PATH_TO_THE_LIFE_TABLE_CSV
uv run python scripts/yll_tables.py gbd
uv run python scripts/gbd_comparison.py FOLDER_WITH_THE_TWO_EXPORTS

# Compare the new calls with the committed manifest (rows without a stored answer are counted and do not fail)
uv run python scripts/check_manifest.py

# 4. Comparisons, post hoc tables, figures and the text
uv run python scripts/sections.py          # skips the life table sensitivity analysis when step 3 was not run
uv run python scripts/posthoc_tables.py
uv run python scripts/amendment11_changes.py   # what amendment 11 changed; needs the git history
uv run python scripts/figures.py
uv run python scripts/render_writeup.py --check
```

`scripts/get_wpp.py` rebuilds the UN population subset that is already in `data/wpp/`. Without step 3 the tables derived from GBD stay as committed, and figure 6 and the GBD numbers in the text are drawn from them.

## Sources

- World Health Organization. WHO Mortality Database, raw data files, downloaded through `who-europe-mcp` in December 2026.
- World Health Organization. WHO methods and data sources for global burden of disease estimates 2000-2023. Global Health Estimates Technical Paper WHO/HSD/DDA/GHE/2026.3. Geneva: WHO; September 2026. Table 2.1.
- WHO Regional Office for Europe. European mortality database (HFA-MDB), through the WHO/Europe data warehouse API, December 2026. Licence CC BY-NC-SA 3.0 IGO. The caveat on under-registration is the note on the measure HFAMDB_113.
- United Nations, Department of Economic and Social Affairs, Population Division (2024). World Population Prospects 2024, Online Edition. Licence CC BY 3.0 IGO.
- Global Burden of Disease Collaborative Network. Global Burden of Disease Study 2023 (GBD 2023) Results. Seattle, United States: Institute for Health Metrics and Evaluation (IHME), 2024. Available from https://vizhub.healthdata.org/gbd-results/.
- Global Burden of Disease Collaborative Network, Institute for Health Metrics and Evaluation (IHME). Global Burden of Disease Study 2023 (GBD 2023) Demographics 1950-2023. Seattle, United States of America: IHME, 2025. https://doi.org/10.6069/6HTR-RB51.
- Eurostat. Revision of the European Standard Population: report of Eurostat's task force. Methodologies and Working papers KS-RA-13-028, 2013 (source of the 1976 European standard population).
- OECD. OECD Reviews of Health Systems: Kazakhstan 2018. Paris: OECD Publishing; 2018. Box 1.2, Ill-defined causes of deaths and other classification issues. https://doi.org/10.1787/9789264289062-en.
- Aimyshev T, Zhakhina G, Yerdessov S, Akhmedullin R, Galiyeva D, Yergaliyev K, Sarria-Santamera A, Semenova Y, Gaipov A. Mortality trends in Kazakhstan: insights from a million of deaths from 2014 to 2022. BMC Public Health. 2025;25:2312. https://doi.org/10.1186/s12889-025-23346-3.
- Akhmedullin R, Zhakhina G, Aimyshev T, Yerdessov S, Khissamutdinov N, Laiskanov I, Galiyeva D, Bekbossynova M, Salustri A, Semenova Y, Dossov M, Gaipov A. Trends in cardiovascular disease mortality in Kazakhstan and the impact of the COVID-19 pandemic: a national health data analysis. BMC Public Health. 2026;26:3637. https://doi.org/10.1186/s12889-026-29248-2.
- Bureau of National Statistics of the Agency for Strategic Planning and Reforms of the Republic of Kazakhstan. The natural movement of the population of the Republic of Kazakhstan (2024), published 12 March 2025, note on the definitions of live birth and stillbirth. https://stat.gov.kz/en/industries/social-statistics/demography/publications/328609/ (read on 9 December 2026).
- National Statistical Committee of the Kyrgyz Republic. Sustainable Development Goals reporting platform, indicator 3.2.1, note on the criteria for live births. https://sustainabledevelopment-kyrgyzstan.github.io/en/3-2-1 (read on 9 December 2026).
- World Health Organization. Emergency use ICD codes for COVID-19 disease outbreak. https://www.who.int/standards/classifications/classification-of-diseases/emergency-use-icd-codes-for-covid-19-disease-outbreak (read on 9 December 2026).
- World Health Organization. International Statistical Classification of Diseases and Related Health Problems 10th Revision, Version for 2019 (COVID-expanded), whose entries for U07.1 and U07.2 list B34.2 among their exclusions. https://icd.who.int/browse10/2019/en (read on 21 December 2026).
- World Health Organization. International guidelines for certification and classification (coding) of COVID-19 as cause of death. Geneva: WHO; 20 April 2020. https://cdn.who.int/media/docs/default-source/classification/icd/covid-19/guidelines-cause-of-death-covid-19-20200420-en.pdf (read on 21 December 2026).
