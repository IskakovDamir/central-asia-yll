"""The comparison with GBD 2023 of ANALYSIS_PLAN.md section 8, as made precise by amendment 5.

GBD files stay outside the repository (IHME's user agreement). docs/gbd-request.md describes the two GBD Results
requests and the reference life table, so that anyone can ask IHME for the same files; scripts take the folder that
holds the exports as an argument.
"""

from __future__ import annotations

import csv
from collections import defaultdict
from pathlib import Path

from cayll.server import RAW, ROOT

GBD_DIR = ROOT.parents[1] / "gbd-data"  # where the author keeps the files; any other folder can be passed instead
EXPORT_PATTERN = "IHME-GBD_2023_DATA-*.csv"  # the name IHME gives every GBD 2023 Results export
LOCATIONS = {"Kazakhstan": "KAZ", "Kyrgyzstan": "KGZ", "Tajikistan": "TJK", "Turkmenistan": "TKM", "Uzbekistan": "UZB"}

# Amendment 5, item 1: each compared group as signed GBD causes.
MAPPING: dict[str, list[tuple[int, str]]] = {
    "neoplasms": [(1, "Neoplasms")],
    "diabetes": [(1, "Diabetes mellitus")],
    "ihd": [(1, "Ischemic heart disease")],
    "cerebrovascular": [(1, "Stroke")],
    "other_circulatory": [(1, "Cardiovascular diseases"), (-1, "Ischemic heart disease"), (-1, "Stroke")],
    "respiratory": [
        (1, "Lower respiratory infections"),
        (1, "Upper respiratory infections"),
        (1, "Chronic respiratory diseases"),
    ],
    "digestive": [(1, "Digestive diseases")],
    "maternal": [(1, "Maternal disorders")],
    "perinatal": [(1, "Neonatal disorders")],
    "congenital": [(1, "Congenital birth defects")],
    "transport": [(1, "Transport injuries")],
    "suicide": [(1, "Self-harm")],
    "homicide": [(1, "Interpersonal violence")],
    "covid": [(1, "COVID-19")],
    "all_causes": [(1, "All causes")],
}
NOT_COMPARED = ("infectious", "other_endocrine", "ill_defined", "other_external", "all_other")


def has_gbd_life_table_answers() -> bool:
    """Whether the YLL answers computed with IHME's reference life table are stored (scripts/pull_yll.py --gbd)."""
    return (RAW / "yll" / "gbd").is_dir()


def load_gbd_numbers(gbd_dir: Path = GBD_DIR) -> dict[tuple[str, int, str], tuple[float, float, float]]:
    """GBD YLL numbers, all ages, both sexes: (iso3, year, cause name) -> (value, lower, upper).

    Reads every GBD 2023 Results export found under ``gbd_dir`` (docs/gbd-request.md lists the two requests).
    """
    exports = sorted(gbd_dir.rglob(EXPORT_PATTERN)) if gbd_dir.is_dir() else []
    if not exports:
        raise FileNotFoundError(f"no GBD Results export ({EXPORT_PATTERN}) under {gbd_dir}; see docs/gbd-request.md")
    out: dict[tuple[str, int, str], tuple[float, float, float]] = {}
    for path in exports:
        with path.open(newline="", encoding="utf-8") as handle:
            for row in csv.DictReader(handle):
                if row["metric_name"] != "Number" or row["age_name"] != "All ages" or row["sex_name"] != "Both":
                    continue
                key = (LOCATIONS[row["location_name"]], int(row["year"]), row["cause_name"])
                out[key] = (float(row["val"]), float(row["lower"]), float(row["upper"]))
    return out


def group_value(numbers: dict, iso3: str, years: list[int], group: str) -> tuple[float, float, float]:
    """A compared group's GBD YLL summed over years: value, and indicative lower and upper sums.

    A cause that is subtracted (other circulatory diseases are cardiovascular diseases minus ischaemic heart
    disease and stroke) takes its upper bound off the lower sum and its lower bound off the upper sum, so the lower
    sum never exceeds the upper sum. The sums are only indicative: GBD's intervals do not add across causes or years.
    """
    totals = defaultdict(float)
    for year in years:
        for sign, cause in MAPPING[group]:
            value, lower, upper = numbers[(iso3, year, cause)]
            totals["val"] += sign * value
            totals["lower"] += lower if sign > 0 else -upper
            totals["upper"] += upper if sign > 0 else -lower
    return totals["val"], totals["lower"], totals["upper"]


def ranks(values: list[float]) -> list[float]:
    """Ranks starting at 1 for the largest value, ties sharing their average rank."""
    order = sorted(range(len(values)), key=lambda i: -values[i])
    out = [0.0] * len(values)
    i = 0
    while i < len(order):
        j = i
        while j + 1 < len(order) and values[order[j + 1]] == values[order[i]]:
            j += 1
        for k in range(i, j + 1):
            out[order[k]] = (i + j) / 2 + 1
        i = j + 1
    return out


def spearman(a: list[float], b: list[float]) -> float:
    """Spearman rank correlation: Pearson correlation of the ranks (handles ties)."""
    ra, rb = ranks(a), ranks(b)
    n = len(a)
    ma, mb = sum(ra) / n, sum(rb) / n
    cov = sum((x - ma) * (y - mb) for x, y in zip(ra, rb, strict=True))
    va = sum((x - ma) ** 2 for x in ra)
    vb = sum((y - mb) ** 2 for y in rb)
    return cov / (va * vb) ** 0.5
