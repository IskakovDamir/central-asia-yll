"""Tables added on 2026-12-09, after the two reviews of the write-up (ANALYSIS_PLAN.md, amendments 7 and 8).

Every function returns the rows of one table of data/derived/. They read only the stored answers under data/raw/
and tables that are already in data/derived/, so none of them needs IHME's files. Tables named posthoc_* answer
questions raised after the results were known. list1_ranking, results_by_sex and gbd_disagreement_counts are
analyses that the plan registered and the first write-up left out. posthoc_kazakhstan_by_age was added after the
second review (amendment 8); the others after the first (amendment 7).
"""

from __future__ import annotations

import csv
import json
import re
import statistics
from collections import defaultdict
from pathlib import Path
from typing import Any

from cayll.deaths import AgeDeaths, group_deaths
from cayll.groups import ICD10_DETAILED
from cayll.server import RAW, ROOT, load, slug
from cayll.tables import window_rows, year_ylls
from cayll.years import COUNTRIES, SEXES, WINDOWS, YEARS
from cayll.yll import wpp_population

Row = dict[str, Any]
DERIVED = ROOT / "data" / "derived"
CIRCULATORY = ("ihd", "cerebrovascular", "other_circulatory")
USABLE = 0.80  # rule 1 of plan section 6
SAME_YEARS = list(range(2011, 2016))  # Turkmenistan's latest window; Tajikistan has no data for these years
SDR_PERIODS = {
    "early": list(range(1991, 1996)),
    "pre_pandemic": list(range(2015, 2020)),
    "pandemic": [2020, 2021],
    "after_pandemic": [2022],
}
# Kazakhstan's two steps: 2008 is the last year before ill-defined causes rise, 2012 the last year of list 101 and
# 2013 the first year of detailed codes. The groups are those that change level at one of the steps.
KAZ_STEP_YEARS = (2008, 2012, 2013)
KAZ_STEP_GROUPS = {
    "circulatory": CIRCULATORY,
    "ill_defined": ("ill_defined",),
    "respiratory": ("respiratory",),
    "digestive": ("digestive",),
    "endocrine": ("diabetes", "other_endocrine"),
    "all_other": ("all_other",),
}
# Children of each List 1 aggregate that has a remainder category (first and last code), read from Table 8 of the
# WHO Mortality Database documentation through cayll.list1.remainders on 2026-12-09. Only list 101 needs them.
REMAINDER_CHILDREN = {
    "1001": (1002, 1025),
    "1026": (1027, 1047),
    "1051": (1052, 1054),
    "1055": (1056, 1057),
    "1058": (1059, 1061),
    "1064": (1065, 1071),
    "1072": (1073, 1077),
    "1078": (1079, 1081),
    "1084": (1085, 1086),
    "1087": (1088, 1091),
}


def read(name: str) -> list[dict[str, str]]:
    with (DERIVED / name).open(newline="") as handle:
        return list(csv.DictReader(handle))


def completeness_by_year() -> dict[tuple[str, int], tuple[float, float]]:
    """Registered and UN-estimated deaths, both sexes, per country and year."""
    rows = read("quality_by_year.csv")
    return {
        (r["iso3"], int(r["year"])): (float(r["registered_deaths"]), float(r["wpp_deaths"]))
        for r in rows
        if r["sex"] == "ALL"
    }


def completeness_over(counts: dict, iso3: str, years: list[int]) -> tuple[float | None, list[int]]:
    """Registered deaths divided by UN-estimated deaths over the years of ``years`` that have registered deaths."""
    used = [y for y in years if (iso3, y) in counts]
    if not used:
        return None, used
    return sum(counts[(iso3, y)][0] for y in used) / sum(counts[(iso3, y)][1] for y in used), used


def year_range(text: str) -> list[int]:
    first, last = text.split("-")
    return list(range(int(first), int(last) + 1))


def death_shares() -> list[Row]:
    """Deaths in each cause group as a share of all registered deaths, per country and year, both sexes.

    Beside the groups of the analysis the table has "circulatory" (the three circulatory groups together) and
    "all_causes" (every registered death), so that a share can be recomputed from the counts.
    """
    rows = []
    for iso3 in COUNTRIES:
        for year in YEARS[iso3]:
            icd_list, groups, answer = group_deaths(iso3, year, "ALL")
            deaths = {group: d.total for group, d in groups.items()}
            deaths["circulatory"] = sum(deaths[g] for g in CIRCULATORY)
            deaths["all_causes"] = float(answer["total"])
            for group, value in deaths.items():
                rows.append(
                    {
                        "iso3": iso3,
                        "year": year,
                        "icd_list": icd_list,
                        "group": group,
                        "deaths": f"{value:.0f}",
                        "share_of_deaths": f"{value / float(answer['total']):.4f}",
                    }
                )
    return rows


def age_bands(parts: list[AgeDeaths]) -> dict[str, float]:
    """Deaths below age 75, from age 75, at 70-74 and at 75-79, added up over ``parts``; unspecified ages apart."""
    for part in parts:
        if part.groups and not {70, 75, 80} <= set(part.groups):
            raise ValueError(f"The age groups {sorted(part.groups)} do not separate 70-74 and 75-79.")

    def between(low: int, high: float) -> float:
        return sum(deaths for part in parts for start, deaths in part.groups.items() if low <= start < high)

    return {
        "deaths": sum(part.total for part in parts),
        "under_75": between(0, 75),
        "age_75_and_over": between(75, float("inf")),
        "age_70_74": between(70, 75),
        "age_75_79": between(75, 80),
        "unspecified_age": sum(part.unspecified for part in parts),
    }


def kazakhstan_by_age() -> list[Row]:
    """Kazakhstan's registered deaths below and from age 75 in the groups that change level at its two steps.

    Both sexes, for 2008, 2012 and 2013 (KAZ_STEP_YEARS). "circulatory" joins the three circulatory groups and
    "endocrine" joins diabetes and other endocrine diseases; "all_other" is the residual group and "all_causes"
    every registered death. The table shows at which ages the counts of each group move. It cannot show which
    deaths moved from one group to another.
    """
    rows = []
    for year in KAZ_STEP_YEARS:
        icd_list, groups, answer = group_deaths("KAZ", year, "ALL")
        cells = {name: [groups[g] for g in members] for name, members in KAZ_STEP_GROUPS.items()}
        cells["all_causes"] = [AgeDeaths.from_answer(answer)]
        for name, parts in cells.items():
            bands = {band: f"{value:.0f}" for band, value in age_bands(parts).items()}
            rows.append({"iso3": "KAZ", "year": year, "icd_list": icd_list, "group": name, **bands})
    return rows


def listed_deaths(answer: dict[str, Any], prefix: str) -> tuple[float | None, float]:
    """Deaths under the codes starting with ``prefix`` in an answer's list of its most frequent codes.

    `who-europe-mcp` lists at most 20 codes per answer. Returns (deaths, at_most). When no such code is listed,
    deaths is None and at_most is the largest count an unlisted code can have, which is 0 when the list holds every
    code with deaths and the smallest listed count otherwise.
    """
    cause = answer["cause"]
    top = cause["top_codes"]
    found = [float(t["deaths"]) for t in top if t["code"].startswith(prefix)]
    if found:
        return sum(found), sum(found)
    return None, 0.0 if cause["codes_matched"] <= len(top) else min(float(t["deaths"]) for t in top)


def covid_codes() -> list[Row]:
    """Deaths under the COVID-19 codes U07.1 and U07.2 beside B34.2, per country and year from 2019, both sexes.

    B34.2 is ICD-10's code for coronavirus infection of unspecified site and belongs to the infectious and
    parasitic group. Its count comes from the most frequent codes of the stored A00-B99 answer and, in the years of
    the latest window, of the stored answer for the List 1 category that holds it (1025). Years reported with
    three-character codes (list 103) have B34 only, which also holds other viral infections of unspecified site.
    """
    rows = []
    for iso3 in COUNTRIES:
        for year in (y for y in YEARS[iso3] if y >= 2019):
            base = Path("deaths") / iso3 / str(year) / "ALL"
            everything = load(base / "all.json")
            detailed = everything["cause"]["icd_list"] == "104"
            covid = load(base / ("U07.1-U07.2.json" if detailed else "U07.json"))
            infectious = load(base / "A00-B99.json")
            answers = [infectious]
            category = Path("deaths_list1") / iso3 / str(year) / "ALL" / "1025.json"
            if (RAW / category).exists():
                answers.append(load(category))
            results = [listed_deaths(a, "B342" if detailed else "B34") for a in answers]
            deaths = next((d for d, _ in results if d is not None), None)
            by_code = {t["code"]: t["deaths"] for t in covid["cause"]["top_codes"]}
            rows.append(
                {
                    "iso3": iso3,
                    "year": year,
                    "icd_list": everything["cause"]["icd_list"],
                    "all_causes": everything["total"],
                    "covid_group": covid["total"],
                    "u071": by_code.get("U071", 0) if detailed else "",
                    "u072": by_code.get("U072", 0) if detailed else "",
                    "infectious": infectious["total"],
                    "coronavirus_code": "B34.2" if detailed else "B34",
                    "coronavirus_code_deaths": "" if deaths is None else f"{deaths:.0f}",
                    "coronavirus_code_at_most": f"{deaths if deaths is not None else min(b for _, b in results):.0f}",
                }
            )
    return rows


def sdr_series(code: str) -> dict[str, dict[int, float]]:
    """HFA-MDB SDR, both sexes, by country or country group and year, from the stored answers of one measure."""
    out: dict[str, dict[int, float]] = defaultdict(dict)
    for path in sorted((RAW / "sdr" / code).glob("data_*.json")):
        for row in json.loads(path.read_text())["result"]["rows"]:
            if row["value"] is not None and row["sex"] == "ALL":
                out[row["country"] or row["country_group"]][int(row["year"])] = float(row["value"])
    return out


def sdr_periods() -> list[Row]:
    """All-cause SDR as a ratio to the WHO European Region by period, beside completeness for the same years.

    The periods separate the years before the pandemic (2015-2019), the pandemic years 2020-2021 and 2022 from the
    latest window of amendment 3. The regional mean is taken over the years the country has.
    """
    data = sdr_series("HFAMDB_113")
    counts = completeness_by_year()
    latest = {
        r["iso3"]: year_range(r["window_years"])
        for r in read("sdr_ratios.csv")
        if r["measure"] == "HFAMDB_113" and r["window"] == "latest"
    }
    rows = []
    for iso3 in COUNTRIES:
        for period, years in {**SDR_PERIODS, "latest": latest[iso3]}.items():
            used = [y for y in years if y in data[iso3] and y in data["WHO_EURO"]]
            if not used:
                continue
            country = statistics.fmean(data[iso3][y] for y in used)
            region = statistics.fmean(data["WHO_EURO"][y] for y in used)
            completeness, with_deaths = completeness_over(counts, iso3, used)
            rows.append(
                {
                    "iso3": iso3,
                    "period": period,
                    "period_years": f"{years[0]}-{years[-1]}",
                    "years_used": " ".join(map(str, used)),
                    "country_sdr": f"{country:.2f}",
                    "who_euro_sdr": f"{region:.2f}",
                    "ratio_to_who_euro": f"{country / region:.3f}",
                    "completeness": "" if completeness is None else f"{completeness:.4f}",
                    "completeness_years": " ".join(map(str, with_deaths)),
                }
            )
    return rows


def benchmarks() -> list[Row]:
    """Two benchmarks of what the registers miss, per country and window, over the years of the GBD comparison.

    Completeness is registered deaths divided by the UN's estimated deaths. The GBD ratio is all-cause YLL from
    registered deaths divided by GBD's YLL (data/derived/gbd_comparison_spearman.csv). The first counts deaths and
    the second weighs each death by age, so they need not agree. Both are checked against the 0.80 threshold of
    plan section 6, which the plan fixed for the first only.
    """
    counts = completeness_by_year()
    rows = []
    for r in read("gbd_comparison_spearman.csv"):
        completeness, _ = completeness_over(counts, r["iso3"], year_range(r["years"]))
        ratio = float(r["all_cause_ratio"])
        rows.append(
            {
                "iso3": r["iso3"],
                "window": r["window"],
                "years": r["years"],
                "completeness": f"{completeness:.4f}",
                "completeness_usable": completeness >= USABLE,
                "gbd_all_cause_ratio": r["all_cause_ratio"],
                "gbd_ratio_usable": ratio >= USABLE,
                "benchmarks_agree": (completeness >= USABLE) == (ratio >= USABLE),
                "gbd_ratio_minus_completeness": f"{ratio - completeness:+.3f}",
            }
        )
    return rows


def between_sensitivity() -> list[Row]:
    """Two checks of the between-country comparison of plan section 7, item 2, both sexes.

    "latest" repeats the latest windows and "same_years" puts every country with data on 2011-2015. In each, the
    age-standardised YLL rate is also divided by registration completeness (adjusted_rate), which assumes that
    unregistered deaths have the ages and causes of registered ones. Ranks are among the countries whose
    completeness is 0.80 or more and that have YLL for the group.
    """
    windows = {
        "latest": WINDOWS["latest"],
        "same_years": {c: SAME_YEARS for c in COUNTRIES if set(SAME_YEARS) <= set(YEARS[c])},
    }
    counts = completeness_by_year()
    rows = []
    for r in window_rows(year_ylls("who_ghe"), wpp_population(), windows):
        if r["sex"] != "ALL":
            continue
        completeness, _ = completeness_over(counts, r["iso3"], windows[r["window"]][r["iso3"]])
        rows.append(
            {
                "variant": r["window"],
                "group": r["group"],
                "iso3": r["iso3"],
                "years": r["years"],
                "standardised_rate": r["standardised_rate"],
                "completeness": f"{completeness:.4f}",
                "included": completeness >= USABLE,
                "adjusted_rate": f"{float(r['standardised_rate']) / completeness:.2f}",
            }
        )
    for column, rank in (("standardised_rate", "rank"), ("adjusted_rate", "adjusted_rank")):
        cells = defaultdict(list)
        for r in rows:
            if r["included"] and float(r[column]) > 0:
                cells[(r["variant"], r["group"])].append(r)
        for r in rows:
            order = sorted(cells[(r["variant"], r["group"])], key=lambda c: -float(c[column]))
            r[rank] = order.index(r) + 1 if r in order else ""
    return rows


def combined_shares() -> list[Row]:
    """Share of YLL and rank with the three circulatory groups joined into one, per country, window and sex."""
    cells: dict[tuple[str, str, str, str], dict[str, float]] = defaultdict(dict)
    for r in read("yll_who_ghe_by_window.csv"):
        if r["window"] in ("early", "latest") and r["group"] != "all_causes":
            cells[(r["iso3"], r["window"], r["years"], r["sex"])][r["group"]] = float(r["yll"])
    rows = []
    for (iso3, window, years, sex), yll in cells.items():
        yll = {"circulatory": sum(yll.pop(g) for g in CIRCULATORY), **yll}
        total = sum(yll.values())
        ranked = sorted(yll, key=lambda g: -yll[g])
        for group, value in yll.items():
            rows.append(
                {
                    "iso3": iso3,
                    "window": window,
                    "years": years,
                    "sex": sex,
                    "group": group,
                    "yll": f"{value:.1f}",
                    "share_of_yll": f"{value / total:.4f}",
                    "rank": ranked.index(group) + 1 if value > 0 else "",
                }
            )
    return rows


def circulatory_change() -> list[Row]:
    """Change between the windows in the age-standardised YLL rate of circulatory groups taken together.

    Standardised rates of groups add up, so each combined rate is a sum of rates in section7_within.csv.
    """
    combinations = {"circulatory": CIRCULATORY, "ihd_and_other_circulatory": ("ihd", "other_circulatory")}
    within = {(r["iso3"], r["sex"], r["group"]): r for r in read("section7_within.csv")}
    rows = []
    for iso3 in COUNTRIES:
        for sex in SEXES:
            for name, groups in combinations.items():
                cells = [within[(iso3, sex, g)] for g in groups]
                early = sum(float(c["early_rate"]) for c in cells)
                latest = sum(float(c["latest_rate"]) for c in cells)
                rows.append(
                    {
                        "iso3": iso3,
                        "sex": sex,
                        "group": name,
                        "early_years": cells[0]["early_years"],
                        "latest_years": cells[0]["latest_years"],
                        "early_rate": f"{early:.2f}",
                        "latest_rate": f"{latest:.2f}",
                        "rate_ratio": f"{latest / early:.3f}",
                        "rate_change_usable": cells[0]["rate_change_usable"],
                    }
                )
    return rows


def uzbekistan_i11() -> list[Row]:
    """Hypertensive heart disease (I11) among Uzbekistan's other circulatory deaths, every ICD-10 year, both sexes.

    Counts come from the 20 most frequent codes of each stored answer, added up by three-character category. I11
    has two four-character codes (I11.0 and I11.9), so its count is complete when both are listed.
    """
    name = f"{slug(ICD10_DETAILED['other_circulatory'][0][1])}.json"
    rows = []
    for year in YEARS["UZB"]:
        path = Path("deaths") / "UZB" / str(year) / "ALL" / name
        if not (RAW / path).exists():
            continue
        answer = load(path)
        categories: dict[str, float] = defaultdict(float)
        for code in answer["cause"]["top_codes"]:
            categories[code["code"][:3]] += float(code["deaths"])
        rows.append(
            {
                "year": year,
                "icd_list": answer["cause"]["icd_list"],
                "other_circulatory_deaths": answer["total"],
                "i11_deaths": f"{categories['I11']:.0f}",
                "i11_share": f"{categories['I11'] / answer['total']:.4f}",
                "largest_listed_category": max(categories, key=lambda c: categories[c]),
            }
        )
    return rows


def list1_ranking() -> list[Row]:
    """Plan section 4.2: registered deaths by most specific List 1 category in each latest window, with ranks.

    The ranking is by registered deaths, since YLL were computed for the broad groups only. Each category carries
    the ICD-10 codes it was asked with. In list 101 (Turkmenistan) a remainder category is its aggregate minus the
    aggregate's subcategories (amendment 2).
    """
    icd10: dict[str, str] = {}
    sums: dict[tuple[str, str], dict[str, float]] = defaultdict(lambda: defaultdict(float))
    for iso3 in COUNTRIES:
        for year in WINDOWS["latest"][iso3]:
            for sex in SEXES:
                deaths, queries, icd_list = {}, {}, ""
                for path in sorted((RAW / "deaths_list1" / iso3 / str(year) / sex).glob("*.json")):
                    record = json.loads(path.read_text())
                    deaths[path.stem] = float(record["result"]["total"])
                    queries[path.stem] = record["arguments"]["cause"]
                    icd_list = record["result"]["cause"]["icd_list"]
                if icd_list == "101":
                    for aggregate, (first, last) in REMAINDER_CHILDREN.items():
                        deaths[f"{aggregate}R"] -= sum(deaths.get(str(c), 0.0) for c in range(first, last + 1))
                else:
                    # Four-character years (list 104) give the full range; three-character years fill what is left.
                    icd10 = {**icd10, **queries} if icd_list == "104" else {**queries, **icd10}
                for code, value in deaths.items():
                    sums[(iso3, sex)][code] += value
    rows = []
    for (iso3, sex), deaths in sums.items():
        years = WINDOWS["latest"][iso3]
        total = sum(deaths.values())
        for rank, code in enumerate(sorted(deaths, key=lambda c: -deaths[c]), start=1):
            rows.append(
                {
                    "iso3": iso3,
                    "years": f"{years[0]}-{years[-1]}",
                    "sex": sex,
                    "code": code,
                    "icd10": icd10[code],
                    "deaths": f"{deaths[code]:.0f}",
                    "share_of_deaths": f"{deaths[code] / total:.4f}",
                    "rank": rank,
                }
            )
    return rows


def results_by_sex() -> list[Row]:
    """Plan section 5: the main measures for men and for women in each window, with the completeness of that sex."""
    quality = {(r["iso3"], r["window"], r["sex"]): r for r in read("quality_by_window.csv")}
    all_causes = {
        (r["iso3"], r["window"], r["sex"]): r for r in read("yll_who_ghe_by_window.csv") if r["group"] == "all_causes"
    }
    leading = {(r["iso3"], r["window"], r["sex"], r["rank"]): r for r in combined_shares()}
    rows = []
    for iso3 in COUNTRIES:
        for window in ("early", "latest"):
            men, women = (float(all_causes[(iso3, window, s)]["standardised_rate"]) for s in ("MALE", "FEMALE"))
            for sex in ("MALE", "FEMALE"):
                q, y = quality[(iso3, window, sex)], all_causes[(iso3, window, sex)]
                first, second = leading[(iso3, window, sex, 1)], leading[(iso3, window, sex, 2)]
                rows.append(
                    {
                        "iso3": iso3,
                        "window": window,
                        "years": y["years"],
                        "sex": sex,
                        "completeness": q["completeness"],
                        "completeness_class": q["completeness_class"],
                        "ill_defined_share": q["ill_defined_share"],
                        "standardised_rate": y["standardised_rate"],
                        "men_to_women_rate_ratio": f"{men / women:.3f}",
                        "yll_per_death": y["yll_per_death"],
                        "leading_group": first["group"],
                        "leading_share": first["share_of_yll"],
                        "second_group": second["group"],
                        "second_share": second["share_of_yll"],
                    }
                )
    return rows


def gbd_disagreement_counts() -> list[Row]:
    """Plan section 8: how many group comparisons with GBD have a ratio below 0.67 or above 1.5."""
    cells: dict[tuple[str, str, str], list[float]] = defaultdict(list)
    for r in read("gbd_comparison.csv"):
        if r["group"] != "all_causes" and r["ratio"] != "":
            cells[(r["iso3"], r["window"], r["years"])].append(float(r["ratio"]))
    cells[("ALL", "both", "")] = [ratio for ratios in cells.values() for ratio in ratios]
    return [
        {
            "iso3": iso3,
            "window": window,
            "years": years,
            "groups_compared": len(ratios),
            "below_0_67": sum(r < 0.67 for r in ratios),
            "above_1_5": sum(r > 1.5 for r in ratios),
            "large_disagreements": sum(r < 0.67 or r > 1.5 for r in ratios),
        }
        for (iso3, window, years), ratios in cells.items()
    ]


def sources() -> list[Row]:
    """What the stored answers record about their sources, with the number of answers that name each one.

    WHO's raw files carry the Last-Modified date, size and ETag that WHO's server sent and the time the server
    downloaded them. HFA-MDB measures carry the API version and the date WHO/Europe last updated the data. The life
    tables carry the SHA-256 of the file the server read. No answer records the version of `who-europe-mcp` or a
    checksum of WHO's zip files.
    """
    found: dict[tuple[str, ...], int] = defaultdict(int)
    for path in sorted(RAW.rglob("*.json")):
        result = json.loads(path.read_text())["result"]
        source = result.get("source") or {}
        for f in source.get("files", []):
            key = ("WHO Mortality Database", f["file"], f["last_modified"], str(f["bytes"]), f["etag"])
            found[(*key, f["downloaded_at"], "")] += 1
        if "api_version" in source:
            item = f"{result.get('code') or result['measure']['code']} (API {source['api_version']})"
            found[("HFA-MDB", item, source["data_updated_on"], "", "", "", "")] += 1
        table = result.get("life_table")
        if isinstance(table, dict):
            origin, _, checksum = table["obtained_from"].removesuffix(")").partition(" (")
            # A local file is named without its folder, which is a path on the author's machine.
            item = origin.rsplit("/", 1)[-1] if origin.startswith("local file ") else origin
            found[(f"life table {table['name']}", item, "", "", "", "", re.search(r"[0-9a-f]{64}", checksum)[0])] += 1
    fields = ("source", "item", "last_modified_or_updated", "bytes", "etag", "downloaded_at", "sha256")
    return [dict(zip(fields, key, strict=True)) | {"answers": n} for key, n in sorted(found.items())]
