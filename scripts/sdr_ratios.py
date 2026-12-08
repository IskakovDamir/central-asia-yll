"""Regional comparison of ANALYSIS_PLAN.md section 7, item 3, with the rules of amendment 3.

Usage: uv run python scripts/sdr_ratios.py

For every HFA-MDB measure stored by scripts/pull_sdr.py, every country and both windows, the script takes the
mean SDR of the country, of the WHO European Region (WHO_EURO) and of the Central Asian group (CARINFONET) over the
window's years that each series has, and the ratio of the country's mean to each regional mean. The early window is
1991-1995. The latest window is the last five years with an all-cause SDR (HFAMDB_113) for the country, except
Tajikistan, whose latest window is 2016-2017 (amendment 3). A ratio is left empty where the country or the region
has no year in the window. Writes data/derived/sdr_ratios.csv.
"""

from __future__ import annotations

import csv
import json
import statistics
from collections import defaultdict

from cayll.server import RAW, ROOT
from cayll.years import COUNTRIES

REGIONS = ("WHO_EURO", "CARINFONET")
EXPECTED_LATEST = {  # amendment 3, item 1
    "KAZ": list(range(2018, 2023)),
    "KGZ": list(range(2018, 2023)),
    "TJK": [2016, 2017],
    "TKM": list(range(2009, 2014)),
    "UZB": list(range(2015, 2020)),
}


def series(code: str) -> tuple[dict[str, dict[int, float]], str]:
    """SDR by country or group and year for one measure, and the measure's name."""
    out: dict[str, dict[int, float]] = defaultdict(dict)
    name = ""
    for path in sorted((RAW / "sdr" / code).glob("data_*.json")):
        result = json.loads(path.read_text())["result"]
        name = result["measure"]["short_name"]
        for row in result["rows"]:
            if row["value"] is not None and row["sex"] == "ALL":
                out[row["country"] or row["country_group"]][int(row["year"])] = float(row["value"])
    return out, name


def mean_over(values: dict[int, float], years: list[int]) -> tuple[float | None, list[int]]:
    used = [y for y in years if y in values]
    return (statistics.fmean(values[y] for y in used) if used else None), used


def main() -> None:
    codes = sorted(p.name for p in (RAW / "sdr").iterdir() if p.is_dir())
    all_cause, _ = series("HFAMDB_113")
    latest = {c: sorted(all_cause[c])[-5:] for c in COUNTRIES}
    latest["TJK"] = [2016, 2017]
    if latest != EXPECTED_LATEST:
        raise SystemExit(f"latest windows differ from amendment 3: {latest}")
    rows = []
    for code in codes:
        data, name = series(code)
        for iso3 in COUNTRIES:
            for window, years in (("early", list(range(1991, 1996))), ("latest", latest[iso3])):
                country_mean, used = mean_over(data[iso3], years)
                row = {
                    "measure": code,
                    "name": name,
                    "iso3": iso3,
                    "window": window,
                    "window_years": f"{years[0]}-{years[-1]}",
                    "country_years": " ".join(map(str, used)),
                    "country_sdr": f"{country_mean:.2f}" if country_mean is not None else "",
                }
                for region in REGIONS:
                    region_mean, region_used = mean_over(data[region], years)
                    key = region.lower()
                    row[f"{key}_years"] = " ".join(map(str, region_used))
                    row[f"{key}_sdr"] = f"{region_mean:.2f}" if region_mean is not None else ""
                    ok = country_mean is not None and region_mean
                    row[f"ratio_to_{key}"] = f"{country_mean / region_mean:.3f}" if ok else ""
                rows.append(row)
    out = ROOT / "data" / "derived" / "sdr_ratios.csv"
    with out.open("w", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)
    print(f"{len(rows)} rows; latest windows { ({c: f'{y[0]}-{y[-1]}' for c, y in latest.items()}) }")
    for r in rows:
        if r["measure"] in ("HFAMDB_113", "HFAMDB_275", "HFAMDB_377", "HFAMDB_782"):
            print(
                f"{r['measure']} {r['iso3']} {r['window']:<6} {r['window_years']}  country {r['country_sdr']:>8}  "
                f"Europe {r['who_euro_sdr']:>8} ratio {r['ratio_to_who_euro']:>6}  "
                f"CARINFONET {r['carinfonet_sdr']:>8} ratio {r['ratio_to_carinfonet']:>6}"
            )


if __name__ == "__main__":
    main()
