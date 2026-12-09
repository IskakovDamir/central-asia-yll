"""Comparison of registered-death YLL with GBD 2023 YLL (ANALYSIS_PLAN.md section 8 and amendment 5).

Usage: uv run python scripts/gbd_comparison.py [GBD_DATA_FOLDER]

Our side is YLL with the GBD 2023 reference life table (scripts/pull_yll.py --gbd), both sexes. GBD's side is the
YLL number, all ages, both sexes, from the two GBD Results exports found under GBD_DATA_FOLDER (docs/gbd-request.md
says how to ask IHME for them). Without the exports or without the stored GBD-life-table answers the script stops
with a message and leaves the tables in data/derived/ as they are. For each country, window and compared group the script writes our YLL, GBD's YLL with the signed sum
of its interval bounds (indicative only; a subtracted cause widens the interval), the ratio of ours to GBD's, each side's share of all-cause YLL and the
difference between the shares, and flags a ratio below 0.67 or above 1.5 as a large disagreement. A second file
gives the Spearman rank correlation of the compared groups per country and window; a group with no YLL in either
source (COVID-19 in the early window) carries no ranking information and is left out of it.

Writes data/derived/gbd_comparison.csv and data/derived/gbd_comparison_spearman.csv. Any publication of these
figures must carry IHME's source line: "Source: Institute for Health Metrics and Evaluation. Used with permission.
All rights reserved."
"""

from __future__ import annotations

import csv
import sys
from pathlib import Path

from cayll.gbd import GBD_DIR, MAPPING, group_value, has_gbd_life_table_answers, load_gbd_numbers, spearman
from cayll.groups import GROUP_ORDER
from cayll.server import ROOT
from cayll.years import COUNTRIES, WINDOWS, YEARS
from cayll.yll import Yll, load_yll

GBD_YEARS = set(range(1991, 1996)) | set(range(2011, 2024))
EXPECTED = {  # amendment 5, item 3
    ("early", c): list(range(1991, 1996)) for c in COUNTRIES
} | {
    ("latest", "KAZ"): list(range(2020, 2024)),
    ("latest", "UZB"): list(range(2020, 2024)),
    ("latest", "KGZ"): list(range(2019, 2024)),
    ("latest", "TJK"): list(range(2018, 2023)),
    ("latest", "TKM"): list(range(2011, 2016)),
}
COMPARED = [g for g in MAPPING if g != "all_causes"]


def ours(iso3: str, years: list[int], group: str) -> float:
    if group == "all_causes":
        return sum(load_yll("gbd", iso3, y, "ALL", g).yll for y in years for g in GROUP_ORDER)
    return sum((load_yll("gbd", iso3, y, "ALL", group) for y in years), Yll()).yll


def main(gbd_dir: Path) -> None:
    if not has_gbd_life_table_answers():
        raise SystemExit("no answers under data/raw/yll/gbd; run scripts/pull_yll.py --gbd first (docs/gbd-request.md)")
    try:
        numbers = load_gbd_numbers(gbd_dir)
    except FileNotFoundError as error:
        raise SystemExit(str(error)) from None
    rows, summary = [], []
    for window in ("early", "latest"):
        for iso3 in COUNTRIES:
            years = [y for y in WINDOWS[window][iso3] if y in GBD_YEARS and y in YEARS[iso3]]
            if years != EXPECTED[(window, iso3)]:
                raise SystemExit(f"{window} {iso3}: years {years} differ from amendment 5")
            our_all = ours(iso3, years, "all_causes")
            gbd_all = group_value(numbers, iso3, years, "all_causes")[0]
            pairs = []
            for group in [*COMPARED, "all_causes"]:
                a = ours(iso3, years, group)
                b, low, high = group_value(numbers, iso3, years, group)
                ratio = a / b if b else None
                share_a, share_b = a / our_all, b / gbd_all
                rows.append(
                    {
                        "iso3": iso3,
                        "window": window,
                        "years": f"{years[0]}-{years[-1]}",
                        "group": group,
                        "yll_registered": f"{a:.0f}",
                        "yll_gbd": f"{b:.0f}",
                        "yll_gbd_lower_sum": f"{low:.0f}",
                        "yll_gbd_upper_sum": f"{high:.0f}",
                        "ratio": f"{ratio:.3f}" if ratio is not None else "",
                        "large_disagreement": "" if ratio is None else ratio < 0.67 or ratio > 1.5,
                        "share_registered": f"{share_a:.4f}",
                        "share_gbd": f"{share_b:.4f}",
                        "share_difference": f"{share_a - share_b:+.4f}",
                    }
                )
                if group != "all_causes" and (a > 0 or b > 0):
                    pairs.append((a, b))
            rho = spearman([p[0] for p in pairs], [p[1] for p in pairs])
            summary.append(
                {
                    "iso3": iso3,
                    "window": window,
                    "years": f"{years[0]}-{years[-1]}",
                    "groups_ranked": len(pairs),
                    "spearman": f"{rho:.3f}",
                    "all_cause_ratio": f"{our_all / gbd_all:.3f}",
                }
            )
    out = ROOT / "data" / "derived"
    for name, data in (("gbd_comparison.csv", rows), ("gbd_comparison_spearman.csv", summary)):
        with (out / name).open("w", newline="") as handle:
            writer = csv.DictWriter(handle, fieldnames=list(data[0]))
            writer.writeheader()
            writer.writerows(data)
    for s in summary:
        print(s)
    print("large disagreements:")
    for r in rows:
        if r["large_disagreement"] is True:
            print(
                f"  {r['iso3']} {r['window']} {r['group']}: ratio {r['ratio']} (ours {r['yll_registered']}, GBD {r['yll_gbd']})"
            )


if __name__ == "__main__":
    main(Path(sys.argv[1]) if len(sys.argv) > 1 else GBD_DIR)
