---
title: "Years of life lost by cause and the quality of registered death data in five Central Asian countries, 1991-2024"
author:
  - name: Damir Iskakov
    affiliation: Independent researcher, Almaty, Kazakhstan
---

**Correspondence.** Questions and comments on this draft go to the issue tracker of the repository that holds the analysis: <https://github.com/IskakovDamir/central-asia-yll/issues>.

# Abstract

**Background.** Cause-of-death statistics in Kazakhstan, Kyrgyzstan, Tajikistan, Turkmenistan and Uzbekistan rest on registered deaths of varying completeness and coding. This study asks which causes cost the most years of life, how this changed since the early 1990s and where the data fall short.

**Methods.** Registered deaths in the WHO Mortality Database were grouped into 19 causes and valued with WHO's standard loss function. The latest five years were compared with 1991-1995 and GBD 2023, and WHO/Europe's national death rates with the WHO European Region's. Rates were compared only where registered deaths reached 0.80 of UN World Population Prospects estimates. The plan was committed before the first stored answer was retrieved; later additions are marked post hoc.

**Results.** Completeness in the latest windows ranged from 0.72 in Tajikistan to 0.97 in Kazakhstan. With its three groups counted together (post hoc), circulatory disease took the largest share of years of life lost (YLL) in every latest window. The age-standardised YLL rate fell to 0.63, 0.66 and 0.60 of its early value in Kazakhstan, Turkmenistan and Uzbekistan, where registration met the rule in both windows. In Kazakhstan, ill-defined causes went from 5.5% of deaths in 2008 to 22.2% in 2012 and 6.6% in 2013, and G93 (other disorders of brain) reached 14.1% in 2024 (post hoc; the OECD described both steps in 2018). Uzbekistan registered no death under the COVID-19 codes and 10,599 under B34.2 (coronavirus infection, unspecified site) in 2020-2024 (post hoc). All five countries had higher all-cause death rates than the WHO European Region in every period examined. Registered all-cause YLL agreed with GBD 2023, which uses these registers, in the latest windows of three countries; 49 of 134 cause comparisons disagreed widely.

**Conclusions.** Cause rankings can be interpreted only alongside the registers' completeness, unusable codes and coding history.

**Keywords:** years of life lost; causes of death; death registration; data quality; vital statistics; Central Asia; WHO Mortality Database

# Introduction

Statistics on causes of death rest on the registration of deaths and on the certification and coding of their causes. Assessments of these systems judge them by the completeness of registration, its coverage of the population and the share of deaths assigned to ill-defined causes [@mathers2005counting], and composite indices add the detail of the cause list, the reporting of age and sex and timeliness [@phillips2014composite]. Worldwide, the share of deaths that are registered has risen little since 2000 [@mikkelsen2015global].

Kazakhstan, Kyrgyzstan, Tajikistan, Turkmenistan and Uzbekistan report their registered deaths by cause, sex and age to the WHO Mortality Database [@who2026mortalitydb]. WHO's Regional Office for Europe, which computes age-standardised death rates from these reports, warns in its note on the all-cause rate (measure `HFAMDB_113`) that its rates for some countries may be biased by under-registration of deaths, particularly in the central Asian republics [@whoeurope2026hfamdb]. Reported infant mortality in the Soviet republics was too low, partly because the Soviet definition of a live birth counted as stillbirths or miscarriages some births that WHO's definition counts as live births [@anderson1986infant; @velkoff1995trends; @guillot2013infant], and official infant mortality may still understate the true level in several countries of the Commonwealth of Independent States, partly because of how live births are defined [@aleshina2005how]. In Kyrgyzstan the decline of infant mortality halted after the break-up of the Soviet Union, contrary to the official statistics [@guillot2013infant]. Work on adult mortality in Kyrgyzstan tested whether artefacts of the data explain differences between ethnic groups and found cultural factors, alcohol in particular, a more plausible explanation [@guillot2011understanding], and an analysis of cause-specific adult mortality in Kyrgyzstan from 1981 to 2010, from unpublished official data, carried broad cause groups across the country's change to ICD-10 in 2000 [@guillot2013divergent]. Across the regions of Russia, the coding of nervous system diseases, ill-defined causes, endocrine disorders and some cardiovascular causes was found to be inconsistent [@danilova2016identifying]. In Kazakhstan, the OECD's review of the health system concluded that the method of classifying causes of death must have changed between 2012 and 2013 [@oecd2018kazakhstan]. An analysis of the national electronic death records found that other disorders of the brain, a category its authors built from G93.4, G93.6 and G93.8, became a leading cause of premature death; the authors read this as either a real rise in neurological conditions or a problem of coding practice, and called for better reporting of causes of death [@aimyshev2025mortality].

Years of life lost (YLL) weigh each death by the years that a person of that age could still expect to live under a standard life table, so that deaths at young ages count more than deaths in old age [@murray1994quantifying; @martinez2019reflection]. Modelled estimates such as those of the Global Burden of Disease Study (GBD) give YLL by cause for every country [@gbd2025causes] and move deaths whose codes they consider unusable to the causes they estimate behind them [@naghavi2010algorithms]. Such estimates make countries comparable, and they place the registered data under layers of correction, while a change of ICD revision or of cause list can break a registered series on its own [@anderson2001comparability; @naghavi2010algorithms].

This study takes the deaths that the five countries registered and reported to WHO as they are, computes YLL by cause for each country from 1991 to its latest year with data, and measures beside each result how far the data can be trusted. Its analysis plan asks which causes cost the five countries the most years of life in the registered data, how that changed between the early 1990s and the most recent years with data, how the countries compare with the WHO European Region, and where the registered data are too thin to answer. A second question compares the registered YLL with the YLL that GBD 2023 estimates for the same countries, causes and years. Beyond the earlier descriptions of Kazakhstan's data, the study applies one plan, committed before the first stored answer was retrieved, to five countries from 1991, sets two benchmarks of missing deaths side by side, compares registered YLL with GBD 2023 by cause, and gives the ages at which Kazakhstan's counts move.

# Methods

## Study design and analysis plan

This is a descriptive study of registered deaths at the national level in the five countries, for both sexes together and for each sex. The analysis plan (`ANALYSIS_PLAN.md` in the repository [@iskakov2026centralasiayll]) was committed on 8 December 2026 at 07:31 UTC (commit `686ec36`), before the first stored answer was retrieved at 07:39 UTC, and it was not registered with an external registry. Six of the twelve amendments are dated before the results they concern, although for amendments 5 and 6 only minutes separate the commit of the amendment from the commit of its results (see "Records and reproducibility"), and amendment 11 corrects a defect in the code that was found after the results were known, so that only the corrected results follow it. Amendment 4, amendments 7 and 8 and amendment 12 were made after results were known, and everything they add is reported as post hoc; amendment 9 and amendment 10 change no result.

The early window is 1991-1995, and the latest window is each country's last five years with data: Kazakhstan 2020-2024, Kyrgyzstan 2019-2023, Tajikistan 2018-2022, Turkmenistan 2011-2015 and Uzbekistan 2020-2024, so Turkmenistan's ends 7 to 9 years before the others. A window needs at least three of its five years with data, and every window of the analysis meets this rule. The early window covers the first years after the break-up of the Soviet Union, when mortality in Kazakhstan rose with economic decline [@becker2005mortality] and Tajikistan was at civil war from 1992 to 1997 [@obrien2021consequences]. The annual all-cause rates move quickly within it (Supplementary Table S1): Kazakhstan's age-standardised YLL rate was 35,548 per 100,000 in 1991 and 46,260 in 1995, and Tajikistan's peaked at 51,641 in 1993. A change between the windows therefore compares this period with latest windows that in four countries include the pandemic years 2020 and 2021.

In outline, registered deaths by cause, sex and age are summed into 19 cause groups, valued with a standard loss function to give YLL and turned into rates, shares and ranks. Registration completeness and the share of ill-defined causes decide, by rules fixed in the plan, which results are read as levels and which only as shares, and the results are compared between windows, between countries, with WHO/Europe's death rates and with GBD 2023, with three sensitivity analyses.

## Data sources

Registered deaths came from the raw ICD-9 and ICD-10 files of the WHO Mortality Database [@who2026mortalitydb], downloaded on 8 December 2026; WHO gives the ICD-9 file as last updated on 29 March 2017 and the ICD-10 files on 1 February 2025 and 23 February 2026. The files give deaths by sex in the age groups of each country's reporting format. The deaths of a cause group are taken in the coarsest age grouping common to all of its codes, and the split of deaths under one year into neonatal and postneonatal deaths is kept where every code of the group that has deaths under one year reports it (amendment 11). From 1991 on, the database holds every year up to each country's last one except 2006-2015 for Tajikistan and 2006-2008 for Uzbekistan, and no year after 2015 for Turkmenistan; these gaps were not filled (Table 1). Population by sex and five-year age group and estimated deaths by sex came from UN World Population Prospects 2024 [@un2024wpp], whose values for 2024 are projections. Deaths were valued with the standard loss function of the WHO Global Health Estimates [@who2026ghemethods, Table 2.1], and in the comparison with GBD and one sensitivity analysis with the GBD 2023 reference life table [@gbd2025demographics]. WHO/Europe's age-standardised death rates came from its European mortality database (HFA-MDB) [@whoeurope2026hfamdb], and GBD 2023 YLL by cause for both sexes from the GBD Results Tool [@gbd2024results]. The author had no access beyond that of any user of these sources.

: Registered deaths by country and window, both sexes, from the WHO Mortality Database. The cause list is the form in which a country reported its deaths: `09B` is the ICD-9 Basic Tabulation List, `09N` the ICD-9 list of some former USSR countries, whose chapters stand for the chapter ranges of the Basic Tabulation List (Table 6 of the database's documentation [@who2026mdbdoc]), `101` the condensed ICD-10 Mortality Tabulation List 1, `103` three-character ICD-10 codes and `104` four-character ICD-10 codes.

| Country | Years with data | Early window | Cause list | Registered deaths | Latest window | Cause list | Registered deaths |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Kazakhstan | 1991-2024 | 1991-1995 | `09B` | 758,069 | 2020-2024 | `104` | 746,857 |
| Kyrgyzstan | 1991-2023 | 1991-1995 | `09N` | 171,561 | 2019-2023 | `104` | 175,042 |
| Tajikistan | 1991-2005, 2016-2022 | 1991-1995 | `09N` | 193,328 | 2018-2022 | `103` | 179,025 |
| Turkmenistan | 1991-2015 | 1991-1995 | `09B+09N` | 149,554 | 2011-2015 | `101` | 152,567 |
| Uzbekistan | 1991-2005, 2009-2024 | 1991-1995 | `09N` | 709,510 | 2020-2024 | `104` | 917,487 |

## Cause groups

The 19 groups of plan section 4.1 add up to all causes. They were chosen because they can be built alike from the ICD-9 Basic Tabulation List, the ICD-9 list of former USSR countries, list 101 and detailed ICD-10 codes (Table 2), and this makes them coarse: the residual group of all other diseases holds, among others, diseases of the nervous system, mental and behavioural disorders and diseases of the genitourinary system, and no group separates liver disease or the causes related to alcohol. The residual group is all causes minus every other group. Checks made before any result found that the chapters of the ICD-9 list of former USSR countries add up to all causes (with calls that were not stored), that no chapter is counted twice beside its items and that no group is negative in any age group. The COVID-19 group holds U07.1 and U07.2, the emergency codes that WHO activated for COVID-19 confirmed by laboratory testing and for COVID-19 diagnosed clinically or epidemiologically [@whoemergencycodes; @who2020covidguidelines; @who2019icd10], and U07 in years with three-character codes, where U07.0 cannot be separated from it (amendment 1 and amendment 2). The plan also registered a ranking of the most specific categories of the ICD-10 Mortality Tabulation List 1 in the latest windows, built from the ICD-10 ranges of Table 8 of the database's documentation [@who2026mdbdoc], which is given by registered deaths because YLL were computed for the broad groups only.

: The 19 cause groups in each cause list [@who2019icd10; @who2026mdbdoc]. The ICD-10 column applies to lists `103` and `104`. In list `09N` the chapters `CH01` to `CH17` stand for the chapters of the Basic Tabulation List (`09B`), and "minus" means that the named items are subtracted. Other external causes include the events of undetermined intent (Y10-Y34). Plan section 4.1 and amendment 1 give the same definitions, and `src/cayll/groups.py` holds them as code.

| Cause group | ICD-10 | ICD-9, list `09B` | ICD-9, list `09N` | ICD-10, list 101 |
| --- | --- | --- | --- | --- |
| Infectious and parasitic diseases | A00-B99 | `B01`-`B07` | `CH01` | `1001` |
| Neoplasms | C00-D48 | `B08`-`B17` | `CH02` | `1026` |
| Diabetes mellitus | E10-E14 | `B181` | `B181` | `1052` |
| Other endocrine, nutritional and metabolic diseases | E00-E07, E15-E88 | `B18`, `B19` minus `B181` | `CH03` minus `B181` | `1051` minus `1052` |
| Ischaemic heart disease | I20-I25 | `B27` | `B27` | `1067` |
| Cerebrovascular disease | I60-I69 | `B29` | `B29` | `1069` |
| Other circulatory diseases | I00-I19, I26-I59, I70-I99 | `B25`, `B26`, `B28`, `B30` | `CH07` minus `B27`, `B29` | `1064` minus `1067`, `1069` |
| Respiratory diseases | J00-J98 | `B31`, `B32` | `CH08` | `1072` |
| Digestive diseases | K00-K92 | `B33`, `B34` | `CH09` | `1078` |
| Maternal conditions | O00-O99 | `B38`-`B41` | `CH11` | `1087` |
| Perinatal conditions | P00-P96 | `B45` | `CH15` | `1092` |
| Congenital anomalies | Q00-Q99 | `B44` | `CH14` | `1093` |
| Ill-defined causes | R00-R99 | `B46` | `CH16` | `1094` |
| Transport injuries | V01-V99 | `B47` | `B47` | `1096` |
| Suicide | X60-X84 | `B54` | `B54` | `1101` |
| Homicide | X85-Y09 | `B55` | `B55` | `1102` |
| Other external causes | W00-X59, Y10-Y89 | `B48`-`B53`, `B56` | `CH17` minus `B47`, `B54`, `B55` | `1095` minus `1096`, `1101`, `1102` |
| COVID-19 | U07.1, U07.2 (U07 in list `103`) | none | none | `1903` |
| All other diseases | every remaining code | every remaining item | every remaining item | every remaining code |

## Years of life lost and rates

For a cause group $g$ in a country, year and sex,

$$\mathrm{YLL}_g = \sum_a D_{g,a}\, L_a ,$$

where $D_{g,a}$ is the number of registered deaths in age group $a$ and $L_a$ the standard loss per death at that age. In the main analysis $L_a$ is the value of the WHO GHE loss function for the age group: deaths under one year take the neonatal and the postneonatal value where the data split them and the mean of the two where they do not, and every age group that starts at 85 or later takes the value for 85 and over. With GBD's reference life table $L_a$ is the life expectancy at the midpoint of the age group, the life expectancy at birth for deaths under one year, and for the open top group at its starting age plus half the width of a five-year group. Deaths of unspecified age are spread in proportion to deaths of known age, $D_{g,a} = K_{g,a}\,(K_g + U_g)/K_g$, where $K_{g,a}$ are the deaths of known age, $K_g$ their sum and $U_g$ the deaths of unspecified age. The YLL are neither discounted nor age-weighted, as in the WHO Global Health Estimates [@who2026ghemethods, section 2.3] and unlike the original disability-adjusted life year, which used both [@murray1994quantifying].

Over a window, YLL and population are summed over the years with data before rates are taken. The crude rate is $\mathrm{YLL}_g/P$ per 100,000, and the age-standardised rate per 100,000 is

$$S_g = \frac{\sum_b w_b\, \mathrm{YLL}_{g,b} / P_b}{\sum_b w_b} ,$$

where $b$ runs over the five-year age groups of the UN's estimates, $P_b$ is their population and $w_b$ are the weights of the 1976 European standard population [@eurostat2013revision], with its two youngest groups joined. Registration completeness is $C = D/E$, the registered deaths from all causes divided by the UN's estimated deaths for the same country, sex and years. Shares of all YLL, ranks and YLL per registered death are reported for each group (Supplementary Tables S2 to S6). The 1976 standard is the one WHO/Europe uses: recomputing its all-cause rates for 130 country-years gave a median absolute difference of 3.4% with the 1976 standard, at most 26%, and 71.2% with the 2013 standard. Where the remaining differences come from, for example from different population figures, was not examined.

## Completeness rules

Under section 6 of the plan, rates of a window whose registration completeness is below 0.80 are shown without being used to compare levels, while cause shares and ranks are always reported with a caveat; the rule applies to each sex separately. The threshold of 0.80 is the plan's own choice and comes from no cited source. Mathers and colleagues counted cause-of-death data as of high quality where registration is more than 90% complete and ill-defined causes are below 10% of deaths, and as of low quality where registration is less than 70% complete or ill-defined causes exceed 20% [@mathers2005counting]; by these two measures alone, which leave out the unusable codes discussed in Results, Kazakhstan's latest window would be of high quality and the latest windows of the other four countries of intermediate quality (post hoc). The plan's lines for ill-defined causes are close to theirs: below 10% of deaths is acceptable, from 10% to 20% brings a caveat, and at 20% or more the detailed ranking is dropped. Every finding about a cause is phrased as a finding about registered deaths.

After the first of two AI reviews of an earlier write-up (see "Analyses added after the results"), the ratio of registered all-cause YLL to GBD 2023's over the same years was added as a second benchmark of missing deaths, against the same threshold (post hoc). Neither benchmark is an independent count: the UN uses deaths registered and reported to WHO where it judges them reliable, adjusts them for completeness and smooths them over time [@un2024wppmethods], and GBD's inputs include vital registration data [@gbd2025causes], so each ratio measures how far the register agrees with a modelled series that was partly built from it. The first benchmark counts deaths, and the second weighs each death by the years of life it lost, so missing deaths at young ages move it most. No direct method of estimating completeness, such as death distribution methods or the empirical model of Adair and Lopez [@adair2018estimating], was applied.

## Comparisons

Within each country, the change of a group's age-standardised YLL rate is the ratio of the latest rate to the early one, usable only if both windows meet the completeness rule for that sex. Every early window uses ICD-9 and every latest window ICD-10, a change of revision that can break cause-specific trends [@anderson2001comparability], so the plan reads no small change as real; it sets no bound for what is small, and the series were not reconstructed across the changes of classification. Kazakhstan's changes in eight cause groups are treated as unreliable (amendment 4 and amendment 7): the three circulatory groups and the residual group were flagged after the YLL were computed, and ill-defined causes, respiratory diseases, digestive diseases and diabetes after the first review (both post hoc). Between the countries, rates are compared in the latest windows that meet the completeness rule.

For the WHO European Region, each country's age-standardised death rate from WHO/Europe is divided by the Region's as a ratio of means over the same calendar years [@whoeurope2026hfamdb]: 1991-1995 and the last five years that the database holds, which are 2018-2022 for Kazakhstan and Kyrgyzstan, 2009-2013 for Turkmenistan, 2015-2019 for Uzbekistan and 2016-2017 for Tajikistan, which are fewer than the plan's rule asks of a window (amendment 3). Where a series lacks some years of a window, its mean is taken over the years it has. The completeness rule is not applied to these ratios: missing deaths lower a country's rate, so a ratio above 1 in a country with incomplete registration understates the gap if the Region's rate is right, and the completeness of the same years is shown beside each ratio. Of the fifteen measures and the ratios to WHO/Europe's Central Asian group (CARINFONET) that the plan registered, this study discusses all causes, circulatory diseases, external causes and ill-defined causes.

For GBD 2023 (amendment 5), registered deaths were valued again with GBD's reference life table, so that both sides value a death with the same life table, and a mapping fixed before the comparison matches 14 of the 19 groups to GBD causes; the others are not compared because GBD spreads or reassigns their deaths. YLL numbers for both sexes are summed over the years of each window that both sources have, which end in 2023 for GBD. The comparison gives the ratio of registered to GBD YLL and the Spearman correlation between the two rankings of the groups, and a ratio below 0.67 or above 1.5 is a large disagreement. The plan expects disagreement and does not decide which source is right. It named GBD 2023 as the modelled comparator, and WHO's Global Health Estimates, which use the loss function of the main analysis, were not used as a second one.

## Sensitivity analyses

Amendment 6 fixed three sensitivity analyses: GBD's reference life table in place of the WHO loss function; pre-pandemic years (2015-2019, or 2016-2019 for Tajikistan, while Turkmenistan keeps 2011-2015) in place of the latest windows; and ill-defined deaths spread over the disease groups in proportion to their deaths within each country, year, sex and age group. It was committed after the YLL of every window had been computed with both life tables, the pre-pandemic windows included, and the largest groups printed as a check, and before any change between windows, comparison between countries or sensitivity result was computed; the comparisons with GBD 2023 and with the WHO European Region had been committed about four minutes earlier (see "Records and reproducibility"). Each sensitivity analysis reports the Spearman correlation between the main and the sensitivity ranking of the groups and every usable change of rate whose sign changes. Spreading in proportion is the simplest assumption; methods that reassign ill-defined deaths by rules for each code and age [@naghavi2010algorithms] could move more of them to particular causes, so this analysis shows one possible reassignment and does not bound the effect.

No uncertainty interval is calculated, because the counts are complete enumerations of registered deaths, and for all causes and for groups with many thousands of deaths in a window the random variation of a rate is far smaller than the systematic errors: deaths that were never registered, causes coded differently over time or between countries, ill-defined causes, the change of ICD revision, the ages of deaths of unspecified age and the UN's modelled denominators. Some groups have a few hundred deaths or fewer in a window for both sexes or for one sex, among them maternal conditions (as few as 29 in Turkmenistan's latest window), other endocrine diseases and, for women in some windows, homicide, and their rates and ratios are read with that in mind. Intervals for the standardised rates were not computed, and GBD's uncertainty intervals were not used in the comparison. The rules fixed in advance, the two benchmarks of completeness and the sensitivity analyses address the systematic errors, and none of them is expressed as an interval.

## Analyses added after the results

Amendment 4 added counts of deaths coded to the nervous system and to G93, other disorders of brain, after Kazakhstan's residual group ranked first by YLL in its latest window. An earlier write-up of this analysis, public in the repository as `WRITEUP.md`, was then reviewed twice on 9 December 2026 by an AI model (Claude), run at the author's request as a separate reviewer that was given the repository and not the reasoning behind the write-up. The first review found conclusions that went further than the data, and the second found no numeric error and sentences that still claimed too much. Amendments 7 and 8 record the changes, and every analysis they added is built from the stored answers and marked post hoc below. Three analyses that the plan had registered, the detailed ranking, the results by sex and the count of large disagreements with GBD, had been left out of the first write-up and were computed after the first review (amendment 7, item 8). Turkmenistan's change of rate after division by completeness was added after the second review (amendment 8). An AI agent (Claude) found the OECD's review of Kazakhstan's health system on 21 December 2026, after this analysis had described Kazakhstan's two steps, and amendment 9 added the citation; no human expert has reviewed the analysis. While this manuscript was drafted on 21 December 2026, AI reviews of the draft (see "Use of AI") led to further readings of the existing tables, each marked post hoc in the text: the share of deaths under unusable codes outside chapter R, the years in which Kazakhstan's registered deaths exceed the UN's estimate, the quality classes of Mathers and colleagues, the break in Kazakhstan's circulatory groups at its change of cause list in 2004, the fall of Turkmenistan's completeness at its change of cause list in 1999, the direction in which a division by completeness would move the changes of Kazakhstan and Uzbekistan, the trend of the share of I11 among Uzbekistan's other circulatory deaths, the two benchmarks set beside the regional ratios of Kyrgyzstan and Uzbekistan, and the reading of the early deaths from respiratory and infectious diseases as deaths of young children. No new table was computed for them, and amendment 12 records them, together with the corrections of the earlier write-up that followed from them.

## Records and reproducibility

Every request for WHO's and WHO/Europe's data and every YLL calculation went through `who-europe-mcp` [@iskakov2026whoeuropemcp], an open-source server that the author built with Claude Code and maintains, which serves WHO's mortality files and WHO/Europe's data to AI agents and scripts through the Model Context Protocol and computes YLL with a chosen life table. Here it was called by scripts, and `data/manifest.csv` lists the 33,381 stored answers with the SHA-256 of each answer and of the arguments of its call; the scripts rebuild the answers from WHO's files. The server's cache downloaded WHO's ICD-9 file at 07:20 UTC, before the plan's commit, with no record of the calls made then. The commits of amendments 5 and 6 precede the commits of their results by about two and three minutes, and several commits share one timestamp. The commit history therefore supports the stated order of plan, amendments and results and cannot prove it. On 21 December 2026 amendment 11 corrected a defect in the code: where another cause group had no deaths, the residual group of all other diseases lost the split of its deaths under one year into neonatal and postneonatal deaths, and these deaths were valued at the mean of the two losses. The 118 YLL calls concerned were made again with each life table. With the WHO loss function their YLL changed by at most 0.03%, with GBD's life table, which does not use the split, they gave the same YLL, and no rank of the main analysis changed; the values of Table 7 and Table S1 that changed are marked. A script fills every result of this manuscript from the derived tables and tests 103 statements that count or rank against them (`paper/claims.csv`); statements outside that list are not tested.

# Results

Table 3 gives the main results for each country with the caveat that limits them most, and the sections below give the evidence for each row. Supplementary Tables S2 to S6 give every cause group of each country in both windows.

: Main results by country, both sexes. The second and third rows are two benchmarks of the deaths that the registers miss; GBD's row covers 2020-2023 for Kazakhstan and Uzbekistan, since GBD 2023 ends in 2023. Rates are compared over time only where the first benchmark is 0.80 or more in both windows. The rows on the largest group count the three circulatory groups as one, a grouping chosen after the results (post hoc).

|  | Kazakhstan | Kyrgyzstan | Tajikistan | Turkmenistan | Uzbekistan |
| --- | --- | --- | --- | --- | --- |
| Latest window | 2020-2024 | 2019-2023 | 2018-2022 | 2011-2015 | 2020-2024 |
| Registered deaths / UN estimate, latest window | 0.97 | 0.77 | 0.72 | 0.84 | 0.85 |
| Registered YLL / GBD YLL, latest window | 1.02 | 0.99 | 0.66 | 0.98 | 0.75 |
| Largest group by YLL, 1991-1995 | circulatory disease, 30.9% | circulatory disease, 24.4% | respiratory diseases, 26.4% | respiratory diseases, 27.8% | respiratory diseases, 27.7% |
| Largest group by YLL, latest window | circulatory disease, 21.5% | circulatory disease, 34.2% | circulatory disease, 36.1% | circulatory disease, 30.1% | circulatory disease, 46.2% |
| Age-standardised YLL rate, latest window / 1991-1995 | 0.63 | not compared | not compared | 0.66 | 0.60 |
| All-cause death rate / WHO European Region, 1991-1995 | 1.32 | 1.31 | 1.17 | 1.44 | 1.19 |
| The same, last years before 2020 | 1.46 (2015-2019) | 1.40 (2015-2019) | 1.37 (2016-2017) | 1.39 (2009-2013) | 1.31 (2015-2019) |
| Main caveat | two shifts in the shares of the cause groups, read here as changes in coding; many deaths coded G93 or R00-R99 | registered deaths below 0.80 of the UN's estimate and falling against it; the GBD benchmark is 0.99 | registration below the rule in both windows; years without data | no data after the latest window; many ill-defined causes | no death under the COVID-19 codes and many under B34.2; many deaths under other circulatory codes; the two benchmarks disagree |

Source: Institute for Health Metrics and Evaluation. Used with permission. All rights reserved.

## Completeness and data quality

![Registered deaths as a share of the deaths estimated in UN World Population Prospects 2024, both sexes, by year. The dashed lines mark the plan's classes of completeness; below 0.80 a window's rates are not used to compare levels. Data: WHO Mortality Database and UN World Population Prospects 2024; table `quality_by_year.csv`.](../figures/fig1_completeness.png)

Kazakhstan registers 0.97 of the deaths that the UN estimates in its latest window, Turkmenistan and Uzbekistan register 0.84 and 0.85, and Kyrgyzstan and Tajikistan fall below the 0.80 threshold (Figure 1). Kyrgyzstan's completeness fell from 0.90 in 2008 to 0.75 in 2023, and Tajikistan's was 0.64 already in the early window. Turkmenistan's latest window is below the rule for women (0.79), so its levels are compared for both sexes and for men only. The UN's series behaves as a model that is partly built from the register [@un2024wppmethods]. Kazakhstan's registered deaths exceed the UN's estimate in 2012, 2019 and 2023 (1.007, 1.003 and 1.002), small excesses that an independent estimate could also show through its own error, and its ratio rises from 0.83 in 1991 to 0.98 in 1995 as registered deaths rise with the mortality of those years, which may reflect the UN's smoothing over time more than a change in registration (post hoc).

: Two benchmarks of registration completeness by country and window, both sexes (post hoc). The first divides registered deaths by the UN's estimated deaths, and the second divides registered all-cause YLL by GBD 2023's all-cause YLL over the same years, with the YLL on both sides computed with GBD's reference life table. The last column says whether the two fall on the same side of 0.80.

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

The two benchmarks fall on the same side of 0.80 in 8 of the 10 country-windows (Table 4). They disagree for Kyrgyzstan's latest window, where registered deaths are 0.77 of the UN's estimate and registered YLL 0.99 of GBD's, and for Uzbekistan's, where the figures are 0.86 and 0.75 over 2020-2023. The first benchmark counts deaths and the second weighs each death by age, both rest on models that use these registers, and this study does not choose between them. Kazakhstan and Turkmenistan pass both benchmarks in both windows, so the falls in their YLL rates reported below hold under either, and Uzbekistan's fall holds under the UN-based rule only. Kyrgyzstan's rates would be comparable under the GBD benchmark, and Tajikistan fails both in both windows.

Ill-defined causes reach 11.6% of registered deaths in Tajikistan's latest window and 13.5% in Turkmenistan's, which puts both under the caveat. Kazakhstan's latest window sits just below the 10% caveat line at 9.8% for both sexes and above it for women (11.2%), and its yearly share peaked at 22.2% in 2012, rose again from 5.9% in 2016 to 13.8% in 2023 and is above 10% in two of the five years of its latest window. The plan's line of 20% applies to windows, and no window reached that share. Deaths of unspecified age are at most 0.2% of deaths in any window for both sexes together and at most 0.3% for one sex.

The share of R00-R99 understates the deaths under codes that algorithms for unusable codes reassign to other causes, which include, beside chapter R, G93.1-G93.6, essential hypertension (I10), heart failure (I50), ill-defined heart disease (I51), atherosclerosis (I70) and events of undetermined intent (Y10-Y34) [@naghavi2010algorithms] (post hoc). In Kazakhstan's latest window the remainder of the nervous system chapter, which holds G93, takes 17.4% of registered deaths and ill-defined causes 9.8%. In Uzbekistan's latest window ill-defined causes take 1.5%, while hypertensive diseases (I10-I13) take 13.6%, other heart diseases (I26-I51, with I50 and I51) 10.0% and atherosclerosis 4.5%, and its other circulatory diseases are 5.72 times GBD's figure. These categories also hold codes that are not reassigned, so their shares show where unusable codes may sit without measuring them. The plan's rule on ill-defined causes was kept as registered.

## Two shifts in Kazakhstan's cause groups

Kazakhstan's data show changes that the plan did not foresee, found after the YLL were computed and refined after both reviews, so this section is post hoc. Figure 2 shows the shares of registered deaths by year, and Table 5 the deaths below and from age 75 in the years around the two steps.

![Kazakhstan: share of registered deaths coded to circulatory diseases, ill-defined causes and the nervous system, and to G93 among them, both sexes, by year (post hoc). The lines break where the data change from the condensed list 101 to detailed ICD-10 codes. Data: WHO Mortality Database; tables `posthoc_death_shares_by_year.csv` and `posthoc_nervous_system.csv`.](../figures/fig3_kazakhstan_coding.png)

: Kazakhstan: registered deaths below age 75 and at ages 75 and over in the groups that change level around the two steps, both sexes (post hoc; `posthoc_kazakhstan_by_age.csv`).

| Cause group | Under 75, 2008 | Under 75, 2012 | Under 75, 2013 | 75 and over, 2008 | 75 and over, 2012 | 75 and over, 2013 |
| --- | --- | --- | --- | --- | --- | --- |
| Circulatory disease | 44,950 | 33,000 | 26,008 | 31,730 | 10,075 | 15,642 |
| Ill-defined causes | 2,861 | 3,250 | 2,689 | 5,418 | 28,481 | 6,278 |
| Respiratory diseases | 5,897 | 8,008 | 8,514 | 1,837 | 1,599 | 7,577 |
| Digestive diseases | 6,756 | 9,028 | 9,735 | 752 | 896 | 3,835 |
| Diabetes and other endocrine diseases | 1,021 | 1,108 | 1,340 | 265 | 223 | 938 |
| Residual group | 3,149 | 5,333 | 6,639 | 327 | 1,226 | 7,700 |
| All causes | 108,135 | 96,903 | 90,325 | 44,131 | 45,821 | 45,787 |

In the first step, which was progressive, circulatory diseases fell from 50.3% of registered deaths in 2008 to 46.4% in 2009, 45.2% in 2010, 35.6% in 2011 and 30.2% in 2012, a fall of 20.1 percentage points that is most of the 28.9 points lost between 2004 and 2024, while ill-defined causes rose from 5.5% to 9.0%, 11.3%, 19.3% and 22.2%, with the steepest change of both from 2010 to 2011. Nearly all of the rise in ill-defined causes and about two thirds of the circulatory fall are at ages 75 and over, and deaths from all causes at these ages changed little (Table 5). In 2012 ill-defined deaths jump from 576 at ages 70-74 to 7,540 at ages 75-79. List 101 does not separate the codes of chapter R, so the code behind this peak at ages 75 and over cannot be identified from these data.

The second step is abrupt and comes with the change of cause list. Until 2012 Kazakhstan's data use the condensed list 101, and from 2013 they use detailed ICD-10 codes. Between 2012 and 2013 ill-defined causes dropped to 6.6% of deaths, while respiratory diseases, digestive diseases, diabetes and the residual group stepped up, the residual group from 4.6% to 10.5%. At ages 75 and over ill-defined deaths fell by 22,203 from 2012 to 2013, and circulatory disease, respiratory, digestive and endocrine diseases and the residual group together rose by 21,673. The circulatory share hardly changed in total (30.2% in 2012 and 30.6% in 2013), and this hides two opposite steps by age: circulatory deaths rose at ages 75 and over and fell below age 75. Below age 75, ill-defined deaths changed little in the three years, while circulatory deaths below age 75 fell in both steps. An earlier change of list also breaks the series: from 2003, the last year with ICD-9, to 2004, the first with list 101, ischaemic heart disease went from 26.2% to 22.8% of deaths and other circulatory diseases from 11.0% to 14.6%.

After the second step, the share of deaths coded G93 grew from 1.6% in 2013 to 14.1% in 2024 (18,760 deaths), all nervous system codes reached 19.1%, and the circulatory share fell further to 22.2%. In the other four countries nervous system codes stay at or below 3.5% of deaths in every ICD-10 year, apart from Uzbekistan in 2022 (5.0%). This study reads the two steps as changes in certification or coding, because the causes change over four years in the first step and from one year to the next in the second, both at one age boundary, while the number of deaths at ages 75 and over stays level. No deaths were moved between groups, because the data cannot show which deaths moved.

## Deaths under B34.2 beside the COVID-19 codes

B34.2, coronavirus infection of unspecified site, is excluded from U07.1 and U07.2 by the notes to these codes and belongs to the infectious group [@who2019icd10]; the stored answers were searched for it after the first review (post hoc). Uzbekistan has no death under the COVID-19 codes in any year, and its deaths under B34.2 rise from at most 6 under all of B34 in 2019 to 5,814 in 2020, 3,866 in 2021 and 806 in 2022. Over 2020-2024 they add up to 10,599, or 56% of Uzbekistan's infectious and parasitic group. B34.2 holds 5,814 of the 37,084 additional deaths registered in 2020 compared with 2019, so these counts show where some COVID-19 deaths were coded; how many such deaths there were cannot be read from them. Kazakhstan has 1,535 deaths under B34.2 in 2020 beside 3,194 under the COVID-19 codes. Kyrgyzstan registered all of its COVID-19 deaths under U07.2, and Tajikistan, whose data have three-character codes, has no death under U07 and none under B34 in 2019-2022. The counts come from lists of at most 20 codes per stored answer, which hold no deaths by age, so the groups stay as registered and Uzbekistan's infectious group in 2020-2024 includes these deaths.

## Deaths from perinatal conditions and the definition of a live birth

Deaths coded to perinatal conditions (P00-P96) follow a live birth, so they exclude stillbirths, and they are not limited to the perinatal period. They rise from 2,187 in 2007 to 4,541 in 2008 in Kazakhstan and from 982 in 2003 to 1,642 in 2004 in Kyrgyzstan, year by year from 310 in 2006 to 1,173 in 2010 and on to 1,555 in 2015 in Turkmenistan, and from 3,291 in 2013 to 4,971 in 2015 in Uzbekistan (post hoc). In Tajikistan they are 407 in 2003 and 1,345 in 2016, and the years without data between them hide any step. Kazakhstan's statistical office states that its definitions of live birth follow WHO's recommendations from 1 January 2008 [@kazstat2025natural], and Kyrgyzstan's that the country adopted WHO's criteria in 2004 [@kyrgyzstatsdg321; @guillot2013infant]. Under the Soviet definition some births that WHO counts as live births were registered as stillbirths or miscarriages [@anderson1986infant; @guillot2013infant], so the change of definition moves such events from foetal deaths to live births and infant deaths, which makes it the likely reason for these two jumps. No such statement was found for Turkmenistan or Uzbekistan, and nothing is concluded about perinatal risk. In the latest windows, registered YLL from perinatal conditions are 0.98, 1.22 and 0.88 of GBD's in Kazakhstan, Kyrgyzstan and Turkmenistan and 0.37 and 0.41 in Tajikistan and Uzbekistan, which is consistent with a different definition of a live birth or with missing neonatal deaths in the last two and proves neither.

## Causes that cost the most years of life

![Share of YLL by cause group in the early window (1991-1995) and the latest window, both sexes, WHO GHE loss function. The rows join groups of the analysis: Circulatory is ischaemic heart disease, cerebrovascular disease and other circulatory diseases; Injuries is the four external groups; the maternal row joins maternal, perinatal and congenital conditions; All other is diabetes, other endocrine diseases and the residual group. COVID-19 holds U07.1 and U07.2 only. Data: WHO Mortality Database; table `yll_who_ghe_by_window.csv`.](../figures/fig4_yll_shares.png)

With the three circulatory groups joined (post hoc; Figure 3), in 1991-1995 respiratory diseases led in Tajikistan, Turkmenistan and Uzbekistan, and circulatory disease led in Kazakhstan and Kyrgyzstan, with 30.9% of YLL in Kazakhstan and 24.4% in Kyrgyzstan, just ahead of respiratory diseases at 22.1%. In the latest windows circulatory disease comes first in every country, from 21.5% of YLL in Kazakhstan to 46.2% in Uzbekistan (Table 3). The group in second place differs: the residual group in Kazakhstan (17.0%), perinatal conditions in Kyrgyzstan (13.8%) and Tajikistan (9.6%), ill-defined causes in Turkmenistan (13.2%) and respiratory diseases in Uzbekistan (8.9%).

Ranked one by one, the 19 groups give other first places. In 1991-1995 respiratory diseases are the largest single group in four of the five countries, and ischaemic heart disease is the largest in Kazakhstan. In the latest windows the first place goes to ischaemic heart disease in Kyrgyzstan, to other circulatory diseases in Tajikistan and Uzbekistan, to ill-defined causes in Turkmenistan, just ahead of ischaemic heart disease, and to the residual group in Kazakhstan. These first places say as much about how the groups are cut as about the causes. In the detailed ranking by registered deaths (Table 6), the first category in Kazakhstan is the remainder of the nervous system chapter, which holds G93, followed by ill-defined causes. Ischaemic heart diseases come first in the other four countries.

: The four largest categories of the ICD-10 Mortality Tabulation List 1 by registered deaths in each latest window, both sexes, with their share of all registered deaths (`list1_ranking.csv`). The short names are the author's; WHO's names are in Table 8 of the database's documentation [@who2026mdbdoc].

| Country and window | First | Second | Third | Fourth |
| --- | --- | --- | --- | --- |
| Kazakhstan, 2020-2024 | remainder of nervous system diseases (G04-G25,G31-G98), 17.4% | ill-defined causes (R00-R99), 9.8% | ischaemic heart diseases (I20-I25), 7.8% | cerebrovascular diseases (I60-I69), 7.3% |
| Kyrgyzstan, 2019-2023 | ischaemic heart diseases (I20-I25), 32.8% | cerebrovascular diseases (I60-I69), 11.5% | perinatal conditions (P00-P96), 5.0% | diseases of the liver (K70-K76), 4.3% |
| Tajikistan, 2018-2022 | ischaemic heart diseases (I20-I25), 14.9% | cerebrovascular diseases (I60-I69), 12.4% | ill-defined causes (R00-R99), 11.6% | hypertensive diseases (I10-I13), 11.2% |
| Turkmenistan, 2011-2015 | ischaemic heart diseases (I20-I25), 22.0% | ill-defined causes (R00-R99), 13.5% | cerebrovascular diseases (I60-I69), 12.5% | hypertensive diseases (I10-I13), 8.7% |
| Uzbekistan, 2020-2024 | ischaemic heart diseases (I20-I25), 25.9% | hypertensive diseases (I10-I13), 13.6% | other heart diseases (I26-I51), 10.0% | cerebrovascular diseases (I60-I69), 6.7% |

## Change between the windows

The age-standardised YLL rate of all causes fell in the three countries whose registration meets the completeness rule in both windows (Table 3): from 40,527 to 25,471 per 100,000 in Kazakhstan, from 45,143 to 29,686 in Turkmenistan and from 37,477 to 22,612 in Uzbekistan. In these three countries infectious and parasitic diseases fell to 0.22 of their early rate in Kazakhstan, 0.21 in Turkmenistan and 0.26 in Uzbekistan, a figure that includes the deaths under B34.2, and neoplasms to 0.41, 0.64 and 0.62. Respiratory diseases fell to 0.26 of their early rate in Turkmenistan and 0.26 in Uzbekistan. Kyrgyzstan's all-cause rate stands at 0.61 of its early value, a change that is usable under the GBD benchmark only (post hoc). Turkmenistan's completeness fell from 0.95 to 0.84 between the windows, and with each rate divided by completeness its latest rate is 0.74 of the early one (post hoc), against 0.66 as registered. Most of that fall in completeness came at the change of cause list (post hoc): from 0.92 in 1998, the last year with ICD-9, to 0.80 in 1999, the first with list 101, as registered deaths went from 29,696 to 25,578, so the division may correct a change in reporting more than a loss of registration. In Kazakhstan completeness rose and in Uzbekistan it fell little, so the same division would make Kazakhstan's fall larger and leave Uzbekistan's close to the registered figure (post hoc); it was computed for Turkmenistan only.

Several larger changes are more likely to come from coding than from disease. In Uzbekistan the three circulatory groups together stand at 0.76 of their early rate (post hoc), far above the 0.60 of all causes, because other circulatory diseases rose to 2.48 times their early rate while ischaemic heart disease fell to 0.55 and cerebrovascular disease to 0.31, and respiratory diseases fell to 0.26. Hypertensive heart disease (I11) is the largest category of other circulatory deaths in Uzbekistan in every ICD-10 year (post hoc). Over these years its share of the group was highest in 2013 and lowest in 2022, falling from 58% to 32%, and it was 37% in 2024, the last year with data. This study reads the pattern as a change in certification that assigns more deaths to other circulatory codes, several of which algorithms for unusable codes reassign [@naghavi2010algorithms]; the data cannot show which deaths would earlier have been certified under other causes. Kazakhstan's figures for circulatory disease (0.36, post hoc), diabetes (1.92) and digestive diseases (1.52) belong to groups that changed level with its two shifts, and Turkmenistan's perinatal conditions (1.33) and congenital anomalies (2.16) may follow the change in the registration of early infant deaths. Tajikistan's YLL per registered death fell from 52.5 in 1991-1995 to 33.1 in 2018-2022; with low completeness in both windows, this fall can come from which deaths are registered as well as from the ages at which people die, so nothing is concluded about a shift of deaths to older ages.

## Men and women

Men's age-standardised YLL rate is 1.43 to 2.10 times women's across the ten country-windows, highest in Kazakhstan in both windows (Supplementary Table S7). Where completeness differs most by sex, in the latest windows of Kyrgyzstan, Tajikistan and Turkmenistan and in both windows of Uzbekistan, part of this ratio is a difference in registration. Circulatory disease leads for both sexes in every latest window except for women in Kazakhstan, where the residual group that holds G93 comes first.

## Between the countries

Of the latest windows, three meet the completeness rule, and two post hoc checks repeat the comparison on the same years for every country, 2011-2015, and with each rate divided by completeness, which assumes that unregistered deaths resemble registered ones (Table 7). Kyrgyzstan also meets the completeness rule on these years (0.83), and Tajikistan has no data for them.

: All-cause age-standardised YLL rate per 100,000 in the four versions of the comparison between the countries, both sexes (post hoc; `posthoc_between_sensitivity.csv`). An asterisk marks a value that amendment 11 corrected.

| Version | Kazakhstan | Kyrgyzstan | Turkmenistan | Uzbekistan |
| --- | --- | --- | --- | --- |
| Latest windows, as registered | 25,471 | below the rule | 29,686 | 22,612 |
| Latest windows, divided by completeness | 26,331 | below the rule | 35,198 | 26,756 |
| Same years, 2011-2015, as registered | 30,122 | 29,000\* | 29,686 | 24,048 |
| Same years, 2011-2015, divided by completeness | 30,523 | 35,087\* | 35,198 | 29,591 |

The four versions give three different orders of Kazakhstan, Turkmenistan and Uzbekistan, and Turkmenistan is first in three of the four. On the same years as registered Kazakhstan leads it by 1.5%, and in the latest windows after the division Uzbekistan passes Kazakhstan by 1.6%; these are the two reversals among Kazakhstan, Turkmenistan and Uzbekistan. On 2011-2015, Kyrgyzstan's rate is third of the four countries as registered and second after the division. No single ranking of the all-cause level is therefore given. Among Kazakhstan, Turkmenistan and Uzbekistan, Kazakhstan has the highest rate for transport injuries in all four versions (662 per 100,000 in Kazakhstan's latest window), while on 2011-2015 Kyrgyzstan's transport rate is slightly above Kazakhstan's as registered. Kazakhstan has the highest rate for suicide in every version, Kyrgyzstan included (472 per 100,000 in Kazakhstan's latest window); events of undetermined intent are counted with other external causes, so this order depends on how many injury deaths each country codes as undetermined, which this study did not measure. Kazakhstan has the lowest rate of ischaemic heart disease in every version (1,851 per 100,000 in Kazakhstan's latest window), a figure that its coding shifts are likely to lower, and Uzbekistan has the highest rate of other circulatory diseases in every version (5,989 per 100,000 in Uzbekistan's latest window), which fits the weight of other circulatory codes in its certificates.

## Against the WHO European Region

![Age-standardised death rates of WHO/Europe's European mortality database as a ratio to the rate of the WHO European Region, both sexes, for all causes, circulatory diseases, external causes and ill-defined causes, on a log scale. Each country's latest years are written under its name. The diamond gives the all-cause ratio of the last five years before the pandemic for Kazakhstan and Kyrgyzstan, and the open square marks Tajikistan's latest value, which rests on two years. Data: WHO Regional Office for Europe; tables `sdr_ratios.csv` and `posthoc_sdr_all_cause_periods.csv`.](../figures/fig5_sdr_ratio.png)

WHO/Europe's death rates rest on the same registered deaths and carry its warning on under-registration [@whoeurope2026hfamdb]: where deaths are missing the true gap to the Region is likely to be wider, and a rise in completeness raises the ratio with no change in mortality.

: All-cause age-standardised death rate as a ratio to the WHO European Region, with registration completeness of the same years in brackets, both sexes (the split by period is post hoc; `posthoc_sdr_all_cause_periods.csv`).

| Country | 1991-1995 | 2015-2019 | 2020-2021 | 2022 | Latest window of the plan |
| --- | --- | --- | --- | --- | --- |
| Kazakhstan | 1.32 (0.90) | 1.46 (0.99) | 1.87 (0.96) | 1.42 (0.95) | 1.61 (0.97), 2018-2022 |
| Kyrgyzstan | 1.31 (0.82) | 1.40 (0.78) | 1.64 (0.78) | 1.37 (0.76) | 1.48 (0.77), 2018-2022 |
| Tajikistan | 1.17 (0.64) | 1.37 (0.73), 2016-2017 | no data | no data | 1.37 (0.73), 2016-2017 |
| Turkmenistan | 1.44 (0.95) | no data | no data | no data | 1.39 (0.84), 2009-2013 |
| Uzbekistan | 1.19 (0.87) | 1.31 (0.82) | no data | no data | 1.31 (0.82), 2015-2019 |

Every ratio in the table is above 1 (Table 8), so all five countries had higher all-cause death rates than the Region in each period (Figure 4). The ratio to the regional rate was higher in the last five years before the pandemic than in 1991-1995 in Kazakhstan (1.32 and 1.46), Kyrgyzstan (1.31 and 1.40) and Uzbekistan (1.19 and 1.31). In Uzbekistan completeness against the UN's estimate fell from 0.87 to 0.82 over the same years, so by the UN-based benchmark the gap to the Region widened (post hoc). The GBD benchmark also fell, from 0.96 in 1991-1995 to 0.75 in 2020-2023, years that the ratio does not cover and that include the pandemic, for which GBD has YLL from COVID-19 while Uzbekistan registered no death under the COVID-19 codes. In Kyrgyzstan completeness against the UN's estimate fell from 0.82 to 0.78, while the GBD benchmark rose from 0.87 to 0.99 (over 1991-1995 and 2019-2023), by a factor of 1.13 against 1.07 for the ratio, so nothing is concluded about Kyrgyzstan's gap (post hoc). In Kazakhstan completeness rose by the same factor as the ratio (1.10), and in Tajikistan the ratio rose by a factor of 1.17 on two years of data while completeness rose by a factor of 1.15, so nothing is concluded about the gap of either country. Turkmenistan's ratio changed little while its completeness fell, so missing deaths may hide a wider gap. For circulatory diseases the latest ratio is 2.58 in Kyrgyzstan and 2.22 in Uzbekistan and only 1.07 in Kazakhstan, which matches the shifts in its cause groups. Tajikistan's ratio for external causes is 0.37, and its ratio for ill-defined causes is 4.01. Injury deaths that are never registered could explain part of the low ratio for external causes, and so could deaths of labour migrants that occur and are registered abroad; this study did not measure either.

## Against the Global Burden of Disease Study 2023

![Registered-death YLL divided by GBD 2023 YLL by cause group, both sexes, with GBD's reference life table on both sides, in the early window (left) and the latest window (right). COVID-19 holds U07.1 and U07.2 only: a zero means that no death was registered under these codes while GBD has YLL for COVID-19, and the word none means that neither source has YLL for it. Data: WHO Mortality Database and GBD 2023 Results; table `gbd_comparison.csv`. Source: Institute for Health Metrics and Evaluation. Used with permission. All rights reserved.](../figures/fig6_gbd_ratio.png)

Registered deaths and GBD 2023 agree on the total for three countries: registered all-cause YLL are 1.02, 0.99 and 0.98 of GBD's in the latest windows of Kazakhstan, Kyrgyzstan and Turkmenistan, and 0.66 and 0.75 in Tajikistan and Uzbekistan (Figure 5). GBD uses these registers as an input, so the agreement says that its model accepts their totals and cannot confirm that they are complete. By cause, the Spearman correlation between the two rankings runs from 0.67 (Tajikistan's latest window) to 0.96 across the ten country-windows, and 49 of the 134 group comparisons are large disagreements, 37 below 0.67 and 12 above 1.5. Tajikistan's latest window has 10 and Uzbekistan's 9, against 1 in the early windows of Kazakhstan and Uzbekistan. Other circulatory diseases are 1.66 to 5.72 times GBD's figure in every country and window. Ischaemic heart disease in Kazakhstan's latest window is 0.47 of GBD's figure, in line with the shifts. Registered COVID-19 deaths give 0.26 of GBD's YLL in Kazakhstan and 0.22 in Kyrgyzstan, and Tajikistan and Uzbekistan registered no death under the COVID-19 codes. Perinatal conditions in Tajikistan (0.37) and Uzbekistan (0.41) fall far below GBD's estimates.

## Sensitivity analyses

Replacing the WHO loss function with GBD's reference life table hardly changes the ranking of cause groups, with a rank correlation with the main analysis of at least 0.993. Pre-pandemic years change it more (at least 0.864), and their use reverses one usable change for both sexes: suicide in Uzbekistan falls by 86 years per 100,000 in the main analysis and stays practically level with the pre-pandemic years. The headline falls depend little on the pandemic years: with the pre-pandemic years the all-cause rate falls to 0.62 of its early value in Kazakhstan and 0.61 in Uzbekistan, against 0.63 and 0.60 in the main analysis, and Kazakhstan's rate in 2015-2019 is 25,290 per 100,000 against 25,471 in 2020-2024. Spreading ill-defined deaths over the disease groups matters most where those deaths are common, with a correlation down to 0.642 for Turkmenistan's men. In Turkmenistan it turns the fall in cerebrovascular YLL into a rise, and it also turns into rises the falls of diabetes, for both sexes and for men, and of other circulatory diseases for men. Two further checks were added after the first review and are post hoc: the comparison between the countries on the same years and with rates divided by completeness (Table 7), and the regional comparison split by period (Table 8).

# Discussion

## Principal findings

Read as registered, the deaths of the five countries show circulatory disease as the largest cause of lost years of life in every latest window when its three groups are counted together (post hoc), a fall in the age-standardised YLL rate in the three countries whose registration is complete enough to compare over time, and higher all-cause death rates than the WHO European Region in every period examined. Each finding has a limit that the data themselves show. Kyrgyzstan and Tajikistan register too few deaths for their rates to be compared, and the two benchmarks of completeness disagree for Kyrgyzstan and Uzbekistan. The cause shares of Tajikistan and Turkmenistan include many ill-defined causes (R00-R99), those of Kazakhstan many deaths under G93 and those of Uzbekistan many deaths under other circulatory codes, several of which algorithms for unusable codes reassign, and Kazakhstan's are affected by two shifts read here as changes in coding. Uzbekistan's registered data point to COVID-19 deaths coded under B34.2, and the order of the countries by all-cause YLL rate depends on the years compared and on the correction for completeness.

As a post hoc interpretation that the tables do not test, part of the fall in the YLL rate reflects fewer registered deaths of children. In 1991-1995 a registered death from respiratory diseases cost 68.7 years of life in Tajikistan, 77.3 in Turkmenistan and 73.0 in Uzbekistan, and a death from infectious diseases 84.2, 81.2 and 77.7, against 52.5, 49.6 and 45.0 for all causes, so many of these deaths were deaths of young children. Respiratory diseases led the early window in these three countries, in Turkmenistan and Uzbekistan respiratory and infectious diseases fell to between 0.21 and 0.26 of their early rates, and circulatory disease, with fewer years lost per death, rose to first place (Supplementary Tables S4 to S6). Since infant deaths were under-registered in the Soviet period and in the 1990s [@velkoff1995trends; @aleshina2005how; @guillot2013infant], the early YLL from respiratory, infectious and perinatal causes are likely to be too low, so the falls of these groups and of all causes may be larger than registered, while the change in the definition of a live birth may raise the later counts of perinatal and congenital conditions.

## Comparison with earlier work

Both of Kazakhstan's steps were described before this analysis. The OECD's review of Kazakhstan's health system reported that the standardised death rate of ill-defined causes more than quadrupled between 2006 and 2012 and dropped in 2013, beside a fall in cardiovascular deaths from 2007, and that the rates of nervous system and genitourinary diseases rose after the change of classification to levels not seen elsewhere in the region [@oecd2018kazakhstan, Box 1.2]. Researchers at Nazarbayev University analysed about a million death records of Kazakhstan's Unified National Electronic Health System for 2014-2022 and found that other disorders of the brain became a leading cause of premature death. They wrote of a concerning rise in neurological disorders, named coding practice as one possible explanation and called for better reporting of causes of death [@aimyshev2025mortality]. This study reads the rise of G93 in the national data as a change in coding, because it follows the change of cause list, has no counterpart in the four neighbouring countries and comes with falls in other groups. A study of cardiovascular mortality from the same records discussed whether coding drift contributed to the fall in cardiovascular mortality that it found for 2022 [@akhmedullin2026trends]. This study adds the ages at which the counts move, the series to 2024, and the comparison with the four neighbouring countries, none of which shows a rise in nervous system codes of this size. Several of the groups that change level in Kazakhstan, among them nervous system diseases, ill-defined causes, endocrine disorders and some cardiovascular causes, overlap with the causes whose coding Danilova and colleagues found inconsistent across the regions of Russia [@danilova2016identifying].

The jumps in deaths from perinatal conditions in Kazakhstan and Kyrgyzstan come in the years in which their statistical offices say they adopted WHO's definition of a live birth. Guillot and colleagues attributed a sharp rise in Kyrgyzstan's reported infant mortality between 2003 and 2005 to the adoption of WHO's definition in 2004, and found separately that infant mortality in Kyrgyzstan stopped declining after independence, contrary to the official statistics based on vital registration [@guillot2013infant]. Official infant mortality in the Commonwealth of Independent States has also been found understated, partly because of how live births were defined [@aleshina2005how].

Reported COVID-19 deaths are known to be unreliable in many countries because of limited testing and inconsistent certification [@msemburi2023who], and GBD 2023 corrects for misclassified COVID-19 deaths [@gbd2025causes]. An analysis of excess mortality found that Uzbekistan and, by up to two orders of magnitude, Tajikistan under-reported their COVID-19 deaths [@karlinsky2021tracking]. Uzbekistan's registered data show one place where such deaths may sit, a code of the infectious group that the note to U07.1 excludes from it. The counts cannot say how many COVID-19 deaths were coded there or elsewhere.

Other circulatory diseases are higher in the registered data than in GBD in every country and window, which fits GBD's practice of moving deaths with unusable codes to the causes behind them [@naghavi2010algorithms], although the exports do not show which codes GBD moved for these countries. Where the two benchmarks of completeness disagree, the choice between them decides whether a country's rates are compared at all. Empirical models offer a third way to estimate completeness [@adair2018estimating], and a recent open data set gives national estimates of the completeness of death registration for 2015 to 2019 [@karlinsky2024international]; neither was used here.

## What users of registered data can take from this

For readers of cause-of-death statistics from these registers, the results suggest that a ranking of causes or a trend in a rate can be read only beside the completeness, the share of ill-defined and other unusable codes and the coding history of the same country and years. Kazakhstan shows that a fall in one group can coincide with rises in others at one age boundary and in the year of a change of cause list, and Uzbekistan that a group defined by codes can be empty while deaths that probably belong to it sit under another code. Levels in incomplete registers can be compared only against a benchmark of completeness, and in Kyrgyzstan the choice of benchmark changes the answer.

## Strengths

The analysis plan was committed before the first stored answer was retrieved, although the server's cache had downloaded WHO's ICD-9 file eleven minutes earlier, and every later change is a dated amendment that says what was decided after the results; the commit history supports this order without proving it, as the Limitations say. The same rules are applied to all five countries, two benchmarks of completeness are set side by side, and every result in the text is filled in from the derived tables by a script that also tests the statements that count or rank. The code is open, and its scripts repeat every request to WHO and WHO/Europe.

## Limitations

Because the analysis counts registered deaths, rates are too low where registration is incomplete, as in Kyrgyzstan's and Tajikistan's latest windows, which are left out of the comparisons, and the missing deaths may differ by cause, sex and age. Completeness is measured for all ages together, so it can hide under-registration of infant deaths, which carry the largest losses; completeness by age, for example of infant deaths against the estimates of the UN Inter-agency Group for Child Mortality Estimation, was not measured. Both benchmarks of completeness come from models that use these registers, they disagree for Kyrgyzstan and Uzbekistan, and no direct estimate of completeness was made. Population figures and estimated deaths come from the UN's modelled series, whose uncertainty this study did not assess, and Turkmenistan leads three of the four versions of the comparison between the countries on these denominators. Migration could bias completeness, the ratio of men's to women's rates and the rates of external causes where migrants stay in the population estimates while their deaths occur and are registered abroad; this study did not measure these effects, and it gives no uncertainty interval.

The share of R00-R99 understates the deaths under unusable codes, such as G93 in Kazakhstan and I10, I50, I51 and I70 in Uzbekistan, and the spread of ill-defined deaths in the sensitivity analysis leaves these codes where they are. The detailed ranking was reported for Kazakhstan although its first two categories hold codes that this study reads as artefacts of coding. Comparisons of suicide and homicide between countries depend on how many injury deaths each country codes as events of undetermined intent, which this study did not measure. The groups are coarse: they do not separate causes related to alcohol, liver disease or kidney disease, the residual group mixes several chapters, and respiratory diseases join deaths of children from pneumonia with deaths of older adults from chronic disease.

Changes between the windows cross the switch from ICD-9 to ICD-10, and the series were not reconstructed across it. In Kazakhstan they also cross two shifts in the shares of the cause groups, in Uzbekistan a shift towards other circulatory codes, and in several countries a likely or possible change in the registration of early infant deaths, which may raise the later counts of perinatal and congenital conditions, so only large changes outside these groups are read. COVID-19 deaths are counted under U07.1 and U07.2 only, and how many of Uzbekistan's COVID-19 deaths were coded elsewhere cannot be read from these data.

The latest windows cover different years, from 2011-2015 in Turkmenistan to 2020-2024 in Kazakhstan and Uzbekistan, and four of them include the COVID-19 pandemic, while the early window covers the post-Soviet rise in mortality and Tajikistan's civil war. Tajikistan has no data for 2006-2015 and Uzbekistan none for 2006-2008, and the UN's figures for 2024 are projections. The detailed ranking is by registered deaths, and a ranking of detailed causes by YLL, which the plan intended, was not computed. The plan also registered ratios to the Central Asian group CARINFONET and regional ratios for eleven further causes, and the difference between each group's share of all YLL in the registered data and in GBD (`gbd_comparison.csv`), none of which this study discusses. The analysis is descriptive: it makes no significance tests, causal claims or forecasts, and it does not fill missing years.

Much of what this study presents was found or corrected after the results were known. Those parts are marked post hoc and listed in amendment 4 and amendments 7 and 8 or, for the readings added while this manuscript was drafted, in amendment 12 and in "Analyses added after the results"; the headline that counts circulatory disease as one group is among them. A defect in the code was also found after the results were known and corrected by amendment 11 (see "Records and reproducibility"). The plan was committed only to a public repository, which is no external registry, so the commit history supports the stated order of plan and results without proving it, and the stored answers do not record which version of the server produced them. The two reviews of the write-up and the reviews of this draft were made by AI models (Claude) run as separate reviewers at the author's request, and no human expert has reviewed the work yet.

# Conclusions

The deaths that Kazakhstan, Kyrgyzstan, Tajikistan, Turkmenistan and Uzbekistan registered and reported to WHO show circulatory disease, with its three groups counted together (post hoc), as the largest cause of lost years of life, and a fall in the age-standardised YLL rate where registration allows the comparison. They also show where they cannot be taken at face value: incomplete registration in two countries, many ill-defined causes in two, many deaths under codes that algorithms for unusable codes reassign in Kazakhstan (G93) and Uzbekistan (several circulatory codes), two shifts in the cause groups of Kazakhstan, and many deaths under B34.2 in Uzbekistan that point to COVID-19 deaths coded there. Cause-specific findings from these registers need their completeness, their share of ill-defined and other unusable codes and their coding history stated beside them.

# Declarations

## Ethics

This study used only aggregate data that are openly available: registered deaths by cause, sex and age group from the raw data files of the WHO Mortality Database, age-standardised death rates from WHO/Europe's European mortality database (HFA-MDB), population and estimated deaths from the United Nations World Population Prospects 2024, and the estimates and reference life table of the Global Burden of Disease Study 2023, which IHME provides free of charge to registered users. No record of an individual was accessed and no person took part in the study, so no approval by an ethics committee was sought.

## Consent

Not applicable, since the study used no data on individual participants.

## Analysis plan

The analysis plan (`ANALYSIS_PLAN.md` in the repository) was committed on 8 December 2026 (commit `686ec36`), before the first stored answer was retrieved, and every later change to it is a dated amendment at its end. The plan was not registered with an external registry, and the commit history supports the stated order of plan and results without proving it. Amendment 4, amendments 7 and 8 and amendment 12 were made after the results were known, and everything they add is marked post hoc. Amendment 11 corrects a defect in the code that was found after the results were known, and it was committed before the corrected results were computed.

## Data availability

The derived tables from which every result of this manuscript is filled, the manifest of every stored answer of the server with its SHA-256 hashes, the subset of World Population Prospects 2024 and the figures are in the public repository <https://github.com/IskakovDamir/central-asia-yll> [@iskakov2026centralasiayll] at the tag [the tag is fixed at submission]. The repository also holds an earlier write-up of the same analysis (`WRITEUP.md`). The raw data files of the WHO Mortality Database are available from WHO at <https://www.who.int/data/data-collection-tools/who-mortality-database>. WHO's terms ask that anyone who wants them be referred to WHO, so they are not redistributed, and the repository's scripts download them and rebuild every stored answer. WHO/Europe's age-standardised death rates are available from the WHO/Europe data gateway (<https://gateway.euro.who.int/>). The GBD 2023 estimates (<https://vizhub.healthdata.org/gbd-results/>) and the GBD 2023 reference life table (record at <https://ghdx.healthdata.org/record/ihme-data/gbd-2023-demographics-1950-2023>, DOI <https://doi.org/10.6069/6HTR-RB51>) are available from IHME under its user agreement. IHME's files are not redistributed; the repository holds the sums of GBD 2023 YLL by country, window and cause group that the comparison uses (`gbd_comparison.csv`), with IHME's source line, and `docs/gbd-request.md` gives the settings of the requests and the checksums of the copies used. Earlier versions of the manifest, up to amendment 10 of the plan, held the registered deaths by age that were passed to the YLL calculation, and they remain in the repository's history. The rows of the 236 answers that amendment 11 replaced remain there as well.

## Code availability

The code is in the same repository under the MIT licence, and `uv.lock` records every dependency. Every request for WHO's and WHO/Europe's data and every YLL calculation went through `who-europe-mcp`, an open-source MCP server that the author built with Claude Code and maintains [@iskakov2026whoeuropemcp], whose code is at <https://github.com/IskakovDamir/who-europe-mcp> under the MIT licence. It is an independent open-source project with no affiliation with the World Health Organization, and the World Health Organization does not endorse it. The repository pinned commit `ec5949b` of the server when the deaths, List 1 and WHO/Europe answers were stored and commit `27571d0` when the YLL and nervous system answers were stored; the stored answers do not record the version that was installed. A script fills every result of the text from the derived tables and fails if a number or a tested statement disagrees with them.

## Funding

[To be completed by the author before submission. The statement says whether the work received specific funding, and whether any third party paid for or provided services for any part of it, including the AI tools and any computing that were used.]

## Competing interests

The author created and maintains `who-europe-mcp`, which was built with Claude Code, the open-source software through which this study requested WHO's and WHO/Europe's data and computed its YLL. [To be completed by the author before submission: any payment for that software, and any other interest over the past three years that could be seen to influence the work.]

## Use of AI

This analysis was made with Claude Code, an AI coding agent made by Anthropic. Claude Code wrote most of the code, ran the analysis and drafted the text. Damir Iskakov set the question, chose the sources, the periods and the comparisons, and is responsible for the content. Separate Claude agents reviewed the work, and the dated amendments record what they found. No human expert has reviewed it yet.

The two reviews of the write-up on 9 December 2026 were made by an AI model (Claude) run at the author's request as a separate reviewer, which was given the repository and not the reasoning behind the write-up, and amendments 7 and 8 of the plan record what each found and what changed. An AI agent (Claude) also found the OECD review that amendment 9 cites, and an AI reviewer (Claude) of amendment 10 found the defect in the code that amendment 11 corrects. Claude Code drafted this manuscript from the write-up and the derived tables, searched for the literature that the Introduction and Discussion cite beyond the write-up's sources, and checked each reference against its DOI record or web page. Separate Claude agents reviewed this draft of the manuscript on 21 December 2026, and amendment 12 records the readings that the manuscript added in response. [To be completed by the author before submission: which sections the author rewrote, and that the author opened and read every reference.]

## Author contributions

Damir Iskakov: conceptualization; methodology (the choice of sources, periods and comparisons); resources; project administration. Software, formal analysis, data curation, visualization and the original draft were produced with Claude Code under the author's direction, as the statement on the use of AI says, and the author is accountable for all of them. [To be confirmed by the author before submission, adding writing (review and editing) once the author has revised the text.]

## Reporting guideline

The manuscript follows the Guidelines for Accurate and Transparent Health Estimates Reporting (GATHER) [@stevens2016gather]. Of the checklist, which is in the repository as `paper/REPORTING_CHECKLIST.md`, the two items on uncertainty intervals, item 13 and item 16, are not met, for the reason given in the Methods.

## Acknowledgements

[An expert reader of the draft is thanked here, by name only with their consent.]

## Sources and licences of the data

Registered deaths come from the WHO Mortality Database of the World Health Organization. The analyses, interpretations and conclusions are the author's, and WHO is responsible only for the provision of the original data. Population and estimated deaths come from World Population Prospects 2024 of the United Nations Population Division (CC BY 3.0 IGO). Age-standardised death rates come from WHO/Europe's European mortality database, under the WHO licence to which the data gateway's link on data sharing points (CC BY-NC-SA 3.0 IGO); the data set's own page names no licence. Every table and figure derived from GBD carries the line "Source: Institute for Health Metrics and Evaluation. Used with permission. All rights reserved." WHO, WHO/Europe, the United Nations and IHME have not reviewed or endorsed this work, and `who-europe-mcp` has no affiliation with WHO.

# References

::: {#refs}
:::

# Supplementary tables

```{=latex}
\setcounter{table}{0}
\renewcommand{\thetable}{S\arabic{table}}
```

: All-cause age-standardised YLL rate per 100,000 by year, both sexes, WHO GHE loss function (`yll_who_ghe_by_year.csv`). Rates of years whose completeness is below 0.80 are shown for context and are not used to compare levels. An asterisk marks a rate that amendment 11 corrected.

| Year | Kazakhstan | Kyrgyzstan | Tajikistan | Turkmenistan | Uzbekistan |
| --- | --- | --- | --- | --- | --- |
| 1991 | 35,548 | 34,916 | 33,386 | 42,613 | 35,688 |
| 1992 | 36,240 | 35,644 | 36,773 | 41,902 | 37,324 |
| 1993 | 41,535 | 38,347 | 51,641 | 47,102 | 38,214 |
| 1994 | 42,880 | 41,578 | 40,923 | 47,740 | 38,604 |
| 1995 | 46,260 | 41,512 | 35,698 | 46,126 | 37,402 |
| 1996 | 46,014 | 38,319 | 33,320 | 47,029 | 36,954 |
| 1997 | 45,047 | 37,889 | 30,029 | 44,204 | 34,413 |
| 1998 | 43,909 | 37,845 | 28,912 | 42,598 | 34,500 |
| 1999 | 41,198 | 35,660 | 27,490 | 36,158 | 31,621 |
| 2000 | 41,959 | 36,630 | 27,785 | 35,928 | 32,215 |
| 2001 | 41,279 | 35,008 | 28,029 | 34,731 | 30,901 |
| 2002 | 40,744 | 36,767 | 28,140 | 35,768 | 31,195 |
| 2003 | 41,886 | 37,306 | 27,225 | 34,788 | 30,221 |
| 2004 | 40,985 | 36,648 | 26,538 | 34,046 | 28,653 |
| 2005 | 41,822 | 37,953 | 28,163 | 34,308 | 29,705 |
| 2006 | 41,175 | 39,291 | no data | 32,967 | no data |
| 2007 | 40,770 | 38,547 | no data | 32,886 | no data |
| 2008 | 38,760 | 37,150 | no data | 32,496 | no data |
| 2009 | 35,407 | 34,999 | no data | 30,548 | 24,855 |
| 2010 | 35,224 | 33,940 | no data | 30,373 | 24,730 |
| 2011 | 33,702 | 32,245\* | no data | 29,742 | 24,668 |
| 2012 | 32,310 | 30,581 | no data | 29,229 | 24,371 |
| 2013 | 29,891 | 28,538 | no data | 29,683 | 23,741 |
| 2014 | 28,060\* | 27,964 | no data | 30,072 | 23,864 |
| 2015 | 27,096 | 26,292 | no data | 29,628 | 23,637 |
| 2016 | 26,078\* | 24,600 | 24,018 | no data | 23,310\* |
| 2017 | 24,748 | 23,976 | 21,925 | no data | 23,483 |
| 2018 | 24,349 | 23,536\* | 21,650 | no data | 22,004 |
| 2019 | 24,374\* | 23,312 | 21,469 | no data | 21,296 |
| 2020 | 28,301 | 27,131 | 26,871 | no data | 24,451 |
| 2021 | 31,129 | 26,213 | 24,093 | no data | 22,754 |
| 2022 | 22,916 | 21,257 | 18,538 | no data | 22,993 |
| 2023 | 24,121 | 20,552 | no data | no data | 22,336 |
| 2024 | 21,564 | no data | no data | no data | 20,876 |

: Kazakhstan: each cause group in the early window (1991-1995) and the latest window (2020-2024), both sexes. Rate is the age-standardised YLL rate per 100,000, share the share of all YLL and rank the rank by YLL. "Coding" marks a change that is treated as unreliable because of a coding shift (`section7_within.csv` and `yll_who_ghe_by_window.csv`).

| Cause group | Rate, early | Share, early | Rank, early | YLL per death, early | Rate, latest | Share, latest | Rank, latest | YLL per death, latest | Latest / early | Note |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Infectious and parasitic diseases | 1,717 | 5.6% | 7 | 62.7 | 378 | 1.8% | 15 | 48.2 | 0.22 |  |
| Neoplasms | 6,440 | 13.6% | 2 | 32.1 | 2,628 | 10.1% | 2 | 31.2 | 0.41 |  |
| Diabetes mellitus | 410 | 0.9% | 16 | 32.1 | 785 | 2.8% | 12 | 23.9 | 1.92 | coding |
| Other endocrine, nutritional and metabolic diseases | 49 | 0.2% | 18 | 58.6 | 64 | 0.3% | 18 | 32.1 | 1.32 |  |
| Ischaemic heart disease | 8,196 | 15.8% | 1 | 23.3 | 1,851 | 6.8% | 8 | 25.2 | 0.23 | coding |
| Cerebrovascular disease | 4,785 | 9.1% | 5 | 22.6 | 1,785 | 6.6% | 9 | 26.2 | 0.37 | coding |
| Other circulatory diseases | 2,811 | 5.9% | 6 | 27.0 | 2,087 | 8.2% | 6 | 32.8 | 0.74 | coding |
| Respiratory diseases | 4,026 | 11.6% | 3 | 45.0 | 2,641 | 9.9% | 3 | 25.9 | 0.66 | coding |
| Digestive diseases | 1,430 | 3.2% | 12 | 35.3 | 2,174 | 8.3% | 5 | 31.4 | 1.52 | coding |
| Maternal conditions | 53 | 0.2% | 17 | 63.6 | 17 | 0.1% | 19 | 60.3 | 0.31 |  |
| Perinatal conditions | 1,123 | 4.7% | 8 | 92.4 | 555 | 3.4% | 10 | 92.6 | 0.49 |  |
| Congenital anomalies | 597 | 2.5% | 14 | 89.5 | 272 | 1.6% | 16 | 86.1 | 0.46 |  |
| Ill-defined causes | 640 | 1.6% | 15 | 26.7 | 2,028 | 8.5% | 4 | 25.1 | 3.17 | coding |
| Transport injuries | 1,219 | 3.9% | 9 | 56.9 | 662 | 2.9% | 11 | 52.6 | 0.54 |  |
| Suicide | 1,249 | 3.7% | 11 | 51.8 | 472 | 2.0% | 14 | 49.3 | 0.38 |  |
| Homicide | 901 | 2.8% | 13 | 54.7 | 138 | 0.6% | 17 | 48.1 | 0.15 |  |
| Other external causes | 3,512 | 10.9% | 4 | 56.6 | 1,566 | 6.9% | 7 | 48.5 | 0.45 |  |
| COVID-19 | 0 | 0.0% |  |  | 621 | 2.3% | 13 | 26.3 |  |  |
| All other diseases | 1,369 | 3.9% | 10 | 48.2 | 4,748 | 17.0% | 1 | 21.3 | 3.47 | coding |
| All causes | 40,527 |  |  | 35.7 | 25,471 |  |  | 29.1 | 0.63 |  |

: Kyrgyzstan: each cause group in the early window (1991-1995) and the latest window (2019-2023), both sexes, as in Supplementary Table S2. Its changes between the windows are not used, because its latest window is below the completeness rule.

| Cause group | Rate, early | Share, early | Rank, early | YLL per death, early | Rate, latest | Share, latest | Rank, latest | YLL per death, latest | Latest / early |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Infectious and parasitic diseases | 1,743 | 7.3% | 6 | 71.6 | 512 | 2.7% | 13 | 48.9 | 0.29 |
| Neoplasms | 4,058 | 7.9% | 5 | 34.0 | 2,830 | 11.1% | 3 | 32.0 | 0.70 |
| Diabetes mellitus | 353 | 0.7% | 16 | 32.1 | 345 | 1.3% | 16 | 30.7 | 0.98 |
| Other endocrine, nutritional and metabolic diseases | 42 | 0.1% | 18 | 61.2 | 21 | 0.1% | 19 | 45.9 | 0.49 |
| Ischaemic heart disease | 6,341 | 10.8% | 2 | 23.6 | 6,517 | 19.3% | 1 | 19.6 | 1.03 |
| Cerebrovascular disease | 5,669 | 9.7% | 3 | 24.3 | 2,561 | 8.7% | 4 | 25.0 | 0.45 |
| Other circulatory diseases | 1,791 | 3.9% | 10 | 37.4 | 1,715 | 6.2% | 5 | 27.4 | 0.96 |
| Respiratory diseases | 5,915 | 22.1% | 1 | 55.4 | 1,341 | 6.1% | 8 | 35.8 | 0.23 |
| Digestive diseases | 1,882 | 4.0% | 9 | 38.1 | 1,451 | 6.1% | 6 | 37.6 | 0.77 |
| Maternal conditions | 73 | 0.3% | 17 | 63.8 | 39 | 0.2% | 18 | 61.7 | 0.54 |
| Perinatal conditions | 1,044 | 6.1% | 7 | 92.4 | 1,621 | 13.8% | 2 | 92.6 | 1.55 |
| Congenital anomalies | 346 | 1.9% | 15 | 86.8 | 269 | 2.2% | 14 | 86.5 | 0.78 |
| Ill-defined causes | 2,088 | 3.5% | 11 | 17.5 | 841 | 4.2% | 9 | 46.3 | 0.40 |
| Transport injuries | 1,000 | 3.2% | 12 | 58.0 | 544 | 3.0% | 11 | 52.1 | 0.54 |
| Suicide | 767 | 2.1% | 13 | 51.7 | 293 | 1.6% | 15 | 53.5 | 0.38 |
| Homicide | 740 | 2.0% | 14 | 52.0 | 109 | 0.6% | 17 | 50.0 | 0.15 |
| Other external causes | 3,013 | 9.7% | 4 | 59.1 | 1,119 | 6.1% | 7 | 52.6 | 0.37 |
| COVID-19 | 0 | 0.0% |  |  | 788 | 2.8% | 12 | 27.5 |  |
| All other diseases | 1,560 | 4.7% | 8 | 53.8 | 717 | 3.8% | 10 | 48.9 | 0.46 |
| All causes | 38,426 |  |  | 40.0 | 23,634 |  |  | 33.3 | 0.61 |

: Tajikistan: each cause group in the early window (1991-1995) and the latest window (2018-2022), both sexes, as in Supplementary Table S2. Its changes between the windows are not used, because both windows are below the completeness rule.

| Cause group | Rate, early | Share, early | Rank, early | YLL per death, early | Rate, latest | Share, latest | Rank, latest | YLL per death, latest | Latest / early |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Infectious and parasitic diseases | 4,249 | 22.1% | 2 | 84.2 | 230 | 1.2% | 14 | 41.9 | 0.05 |
| Neoplasms | 2,932 | 3.9% | 9 | 36.0 | 1,945 | 9.1% | 5 | 37.1 | 0.66 |
| Diabetes mellitus | 611 | 0.8% | 15 | 34.4 | 1,539 | 5.6% | 10 | 29.5 | 2.52 |
| Other endocrine, nutritional and metabolic diseases | 68 | 0.2% | 18 | 72.1 | 7 | 0.0% | 18 | 38.5 | 0.10 |
| Ischaemic heart disease | 6,207 | 6.3% | 5 | 22.9 | 3,426 | 11.1% | 2 | 24.6 | 0.55 |
| Cerebrovascular disease | 3,267 | 3.3% | 10 | 22.9 | 3,002 | 10.6% | 3 | 28.3 | 0.92 |
| Other circulatory diseases | 3,829 | 4.4% | 7 | 26.5 | 4,507 | 14.4% | 1 | 23.8 | 1.18 |
| Respiratory diseases | 6,720 | 26.4% | 1 | 68.7 | 1,653 | 7.4% | 7 | 34.8 | 0.25 |
| Digestive diseases | 1,500 | 2.4% | 12 | 41.9 | 910 | 4.2% | 11 | 36.8 | 0.61 |
| Maternal conditions | 136 | 0.4% | 17 | 62.8 | 11 | 0.1% | 17 | 57.0 | 0.08 |
| Perinatal conditions | 1,033 | 6.5% | 4 | 92.4 | 691 | 9.6% | 4 | 92.1 | 0.67 |
| Congenital anomalies | 245 | 1.5% | 14 | 90.2 | 577 | 7.8% | 6 | 89.1 | 2.35 |
| Ill-defined causes | 1,962 | 4.6% | 6 | 47.2 | 2,119 | 6.2% | 9 | 17.7 | 1.08 |
| Transport injuries | 597 | 1.5% | 13 | 59.7 | 215 | 1.5% | 13 | 53.4 | 0.36 |
| Suicide | 246 | 0.5% | 16 | 53.6 | 125 | 0.9% | 15 | 55.2 | 0.51 |
| Homicide | 1,128 | 2.5% | 11 | 56.0 | 27 | 0.2% | 16 | 54.1 | 0.02 |
| Other external causes | 3,226 | 8.4% | 3 | 61.7 | 389 | 3.0% | 12 | 56.9 | 0.12 |
| COVID-19 | 0 | 0.0% |  |  | 0 | 0.0% |  |  |  |
| All other diseases | 1,742 | 4.4% | 8 | 56.9 | 1,143 | 7.0% | 8 | 45.2 | 0.66 |
| All causes | 39,698 |  |  | 52.5 | 22,516 |  |  | 33.1 | 0.57 |

: Turkmenistan: each cause group in the early window (1991-1995) and the latest window (2011-2015), both sexes, as in Supplementary Table S2.

| Cause group | Rate, early | Share, early | Rank, early | YLL per death, early | Rate, latest | Share, latest | Rank, latest | YLL per death, latest | Latest / early |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Infectious and parasitic diseases | 3,754 | 15.4% | 2 | 81.2 | 779 | 3.7% | 12 | 58.7 | 0.21 |
| Neoplasms | 4,200 | 5.7% | 6 | 36.1 | 2,673 | 7.7% | 7 | 37.4 | 0.64 |
| Diabetes mellitus | 607 | 0.8% | 15 | 34.2 | 598 | 1.5% | 13 | 34.1 | 0.98 |
| Other endocrine, nutritional and metabolic diseases | 56 | 0.2% | 18 | 66.4 | 19 | 0.1% | 17 | 51.7 | 0.34 |
| Ischaemic heart disease | 11,375 | 11.9% | 3 | 24.0 | 6,296 | 13.0% | 2 | 24.2 | 0.55 |
| Cerebrovascular disease | 4,013 | 4.4% | 8 | 26.5 | 3,817 | 8.4% | 6 | 27.6 | 0.95 |
| Other circulatory diseases | 4,466 | 6.2% | 5 | 33.8 | 3,586 | 8.7% | 5 | 29.3 | 0.80 |
| Respiratory diseases | 6,931 | 27.8% | 1 | 77.3 | 1,787 | 10.7% | 3 | 77.6 | 0.26 |
| Digestive diseases | 2,092 | 3.3% | 10 | 41.4 | 2,179 | 7.3% | 8 | 42.8 | 1.04 |
| Maternal conditions | 94 | 0.3% | 17 | 62.5 | 5 | 0.0% | 18 | 60.0 | 0.06 |
| Perinatal conditions | 1,090 | 5.5% | 7 | 92.4 | 1,451 | 10.0% | 4 | 92.4 | 1.33 |
| Congenital anomalies | 401 | 2.0% | 13 | 89.8 | 867 | 5.9% | 9 | 91.5 | 2.16 |
| Ill-defined causes | 1,187 | 2.6% | 11 | 47.0 | 3,481 | 13.2% | 1 | 40.1 | 2.93 |
| Transport injuries | 838 | 2.2% | 12 | 61.1 | 154 | 0.8% | 14 | 57.4 | 0.18 |
| Suicide | 413 | 1.0% | 14 | 57.3 | 115 | 0.6% | 15 | 60.0 | 0.28 |
| Homicide | 314 | 0.7% | 16 | 56.8 | 78 | 0.4% | 16 | 54.0 | 0.25 |
| Other external causes | 2,037 | 6.7% | 4 | 70.2 | 925 | 4.2% | 10 | 53.5 | 0.45 |
| COVID-19 | 0 | 0.0% |  |  | 0 | 0.0% |  |  |  |
| All other diseases | 1,273 | 3.4% | 9 | 61.0 | 876 | 4.0% | 11 | 55.7 | 0.69 |
| All causes | 45,143 |  |  | 49.6 | 29,686 |  |  | 41.0 | 0.66 |

: Uzbekistan: each cause group in the early window (1991-1995) and the latest window (2020-2024), both sexes, as in Supplementary Table S2.

| Cause group | Rate, early | Share, early | Rank, early | YLL per death, early | Rate, latest | Share, latest | Rank, latest | YLL per death, latest | Latest / early |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Infectious and parasitic diseases | 2,039 | 9.9% | 3 | 77.7 | 526 | 2.6% | 12 | 39.4 | 0.26 |
| Neoplasms | 3,231 | 6.1% | 7 | 36.5 | 1,998 | 8.8% | 4 | 35.0 | 0.62 |
| Diabetes mellitus | 585 | 1.0% | 15 | 33.5 | 860 | 3.4% | 10 | 29.6 | 1.47 |
| Other endocrine, nutritional and metabolic diseases | 64 | 0.3% | 17 | 80.0 | 15 | 0.1% | 18 | 35.5 | 0.23 |
| Ischaemic heart disease | 9,774 | 12.2% | 2 | 20.6 | 5,323 | 19.0% | 2 | 23.3 | 0.55 |
| Cerebrovascular disease | 4,593 | 6.2% | 6 | 22.8 | 1,432 | 5.3% | 6 | 24.8 | 0.31 |
| Other circulatory diseases | 2,418 | 4.3% | 9 | 32.8 | 5,989 | 21.9% | 1 | 23.3 | 2.48 |
| Respiratory diseases | 5,853 | 27.7% | 1 | 73.0 | 1,540 | 8.9% | 3 | 47.9 | 0.26 |
| Digestive diseases | 2,005 | 4.2% | 10 | 40.2 | 1,053 | 4.8% | 8 | 37.5 | 0.53 |
| Maternal conditions | 47 | 0.2% | 18 | 63.1 | 17 | 0.1% | 17 | 63.1 | 0.36 |
| Perinatal conditions | 1,160 | 7.3% | 4 | 92.4 | 841 | 7.5% | 5 | 92.5 | 0.72 |
| Congenital anomalies | 327 | 2.0% | 12 | 90.3 | 254 | 2.1% | 13 | 73.8 | 0.78 |
| Ill-defined causes | 706 | 1.5% | 13 | 34.9 | 314 | 1.5% | 15 | 31.1 | 0.45 |
| Transport injuries | 690 | 2.3% | 11 | 60.5 | 439 | 2.6% | 11 | 53.0 | 0.64 |
| Suicide | 414 | 1.2% | 14 | 55.9 | 328 | 2.0% | 14 | 59.2 | 0.79 |
| Homicide | 315 | 0.9% | 16 | 55.0 | 31 | 0.2% | 16 | 52.6 | 0.10 |
| Other external causes | 1,597 | 6.9% | 5 | 71.2 | 678 | 4.3% | 9 | 58.7 | 0.42 |
| COVID-19 | 0 | 0.0% |  |  | 0 | 0.0% |  |  |  |
| All other diseases | 1,657 | 5.6% | 8 | 59.9 | 977 | 5.2% | 7 | 40.7 | 0.59 |
| All causes | 37,477 |  |  | 45.0 | 22,612 |  |  | 31.7 | 0.60 |

: Registration completeness, age-standardised YLL rate per 100,000 and the largest group (circulatory disease as one group) by sex, country and window (`results_by_sex.csv`).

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
