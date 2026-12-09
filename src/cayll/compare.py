"""Comparisons of ANALYSIS_PLAN.md section 7 (items 1 and 2) and the differences reported for section 9.

The rules are those of amendment 6. Window tables come from `cayll.tables.window_rows`; quality classes from
data/derived/quality_by_window.csv, looked up by country, years and sex so that a replaced window (the
pre-pandemic sensitivity analysis) gets its own classes.
"""

from __future__ import annotations

import csv
from typing import Any

from cayll.gbd import spearman
from cayll.groups import GROUP_ORDER
from cayll.server import ROOT

Row = dict[str, Any]
# Kazakhstan's groups whose change between the windows is not read as real. Amendment 4 named the three circulatory
# groups and the residual group. Amendment 7 adds the four groups whose share of deaths steps at the 2012 to 2013
# change of cause list: ill-defined causes fall and respiratory diseases, digestive diseases and diabetes rise.
KAZ_UNRELIABLE = (
    "ihd",
    "cerebrovascular",
    "other_circulatory",
    "all_other",
    "ill_defined",
    "respiratory",
    "digestive",
    "diabetes",
)


def quality() -> dict[tuple[str, str, str], Row]:
    with (ROOT / "data" / "derived" / "quality_by_window.csv").open(newline="") as handle:
        return {(r["iso3"], r["years"], r["sex"]): r for r in csv.DictReader(handle)}


def usable(q: Row) -> bool:
    """Rule 1 of section 6: rates are used for comparing levels only at completeness 0.80 or more."""
    return q["completeness_class"] in ("high", "moderate")


def _index(rows: list[Row]) -> dict[tuple[str, str, str, str], Row]:
    return {(r["iso3"], r["window"], r["sex"], r["group"]): r for r in rows}


def within(rows: list[Row], q: dict[tuple[str, str, str], Row]) -> list[Row]:
    """Section 7, item 1: each group's change between the early and the latest window, per country and sex."""
    idx = _index(rows)
    out = []
    for (iso3, window, sex, group), late in idx.items():
        if window != "latest":
            continue
        early = idx[(iso3, "early", sex, group)]
        qe, ql = q[(iso3, early["years"], sex)], q[(iso3, late["years"], sex)]
        e_rate, l_rate = float(early["standardised_rate"]), float(late["standardised_rate"])
        out.append(
            {
                "iso3": iso3,
                "sex": sex,
                "group": group,
                "early_years": early["years"],
                "latest_years": late["years"],
                "early_rate": early["standardised_rate"],
                "latest_rate": late["standardised_rate"],
                "rate_difference": f"{l_rate - e_rate:.2f}",
                "rate_ratio": f"{l_rate / e_rate:.3f}" if e_rate else "",
                "rate_change_usable": usable(qe) and usable(ql),
                "early_share": early["share_of_yll"],
                "latest_share": late["share_of_yll"],
                "share_difference": (
                    f"{float(late['share_of_yll']) - float(early['share_of_yll']):+.4f}"
                    if early["share_of_yll"] and late["share_of_yll"]
                    else ""
                ),
                "early_rank": early["rank"],
                "latest_rank": late["rank"],
                "early_completeness": qe["completeness_class"],
                "latest_completeness": ql["completeness_class"],
                "early_ill_defined": qe["ill_defined_class"],
                "latest_ill_defined": ql["ill_defined_class"],
                "unreliable_coding_change": iso3 == "KAZ" and group in KAZ_UNRELIABLE,
            }
        )
    return out


def between(rows: list[Row], q: dict[tuple[str, str, str], Row]) -> list[Row]:
    """Section 7, item 2: latest-window rates by group across the countries with completeness of 0.80 or more."""
    latest = [r for r in rows if r["window"] == "latest"]
    out = []
    for sex in sorted({r["sex"] for r in latest}):
        for group in [*GROUP_ORDER, "all_causes"]:
            cells = [r for r in latest if r["sex"] == sex and r["group"] == group]
            included = [r for r in cells if usable(q[(r["iso3"], r["years"], sex)])]
            # A country with no YLL for the group (COVID-19 outside the pandemic years, or none registered) gets no rank.
            order = sorted(
                (r for r in included if float(r["standardised_rate"]) > 0), key=lambda r: -float(r["standardised_rate"])
            )
            for r in cells:
                qr = q[(r["iso3"], r["years"], sex)]
                out.append(
                    {
                        "sex": sex,
                        "group": group,
                        "iso3": r["iso3"],
                        "years": r["years"],
                        "standardised_rate": r["standardised_rate"],
                        "completeness": qr["completeness"],
                        "completeness_class": qr["completeness_class"],
                        "included": r in included,
                        "rank_among_included": order.index(r) + 1 if r in order else "",
                    }
                )
    return out


def differences(name: str, main: list[Row], other: list[Row], main_w: list[Row], other_w: list[Row],
                main_b: list[Row], other_b: list[Row]) -> tuple[list[Row], list[Row]]:  # fmt: skip
    """Amendment 6, item 5: what a sensitivity analysis changes against the main analysis."""
    found: list[Row] = []
    correlations: list[Row] = []
    a, b = _index(main), _index(other)
    for key, ra in a.items():
        iso3, window, sex, group = key
        if group != "all_causes":
            continue
        groups = [
            g
            for g in GROUP_ORDER
            if float(a[(iso3, window, sex, g)]["yll"]) > 0 or float(b[(iso3, window, sex, g)]["yll"]) > 0
        ]
        rho = spearman([float(a[(iso3, window, sex, g)]["yll"]) for g in groups],
                       [float(b[(iso3, window, sex, g)]["yll"]) for g in groups])  # fmt: skip
        correlations.append(
            {"sensitivity": name, "iso3": iso3, "window": window, "sex": sex,
             "main_years": ra["years"], "sensitivity_years": b[key]["years"], "groups": len(groups),
             "spearman": f"{rho:.3f}"}
        )  # fmt: skip
        for g in groups:
            ma, mb = a[(iso3, window, sex, g)]["rank"], b[(iso3, window, sex, g)]["rank"]
            if ma != mb:
                found.append({"sensitivity": name, "kind": "rank within country", "iso3": iso3, "window": window,
                              "sex": sex, "group": g, "main": ma, "sensitivity_value": mb})  # fmt: skip
    wa = {(r["iso3"], r["sex"], r["group"]): r for r in main_w}
    for r in other_w:
        m = wa[(r["iso3"], r["sex"], r["group"])]
        if m["rate_change_usable"] and r["rate_change_usable"]:
            sa, sb = float(m["rate_difference"]), float(r["rate_difference"])
            # Only opposite signs count: a change that becomes zero (COVID-19 before the pandemic, or the emptied
            # ill-defined group) is not reversed.
            if sa * sb < 0:
                found.append({"sensitivity": name, "kind": "sign of rate change", "iso3": r["iso3"], "window": "",
                              "sex": r["sex"], "group": r["group"], "main": m["rate_difference"],
                              "sensitivity_value": r["rate_difference"]})  # fmt: skip
        elif m["rate_change_usable"] != r["rate_change_usable"]:
            found.append({"sensitivity": name, "kind": "rate change usable", "iso3": r["iso3"], "window": "",
                          "sex": r["sex"], "group": r["group"], "main": m["rate_change_usable"],
                          "sensitivity_value": r["rate_change_usable"]})  # fmt: skip
    ba = {(r["sex"], r["group"], r["iso3"]): r for r in main_b}
    for r in other_b:
        m = ba[(r["sex"], r["group"], r["iso3"])]
        if (m["included"], m["rank_among_included"]) != (r["included"], r["rank_among_included"]):
            found.append({"sensitivity": name, "kind": "rank between countries", "iso3": r["iso3"], "window": "latest",
                          "sex": r["sex"], "group": r["group"],
                          "main": m["rank_among_included"] if m["included"] else "not included",
                          "sensitivity_value": r["rank_among_included"] if r["included"] else "not included"})  # fmt: skip
    return found, correlations
