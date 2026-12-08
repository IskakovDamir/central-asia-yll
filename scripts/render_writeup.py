"""Render WRITEUP.md from writeup/WRITEUP.template.md, filling every number from the tables in data/derived/.

Usage:
    uv run python scripts/render_writeup.py          # writes WRITEUP.md and writeup/numbers.csv
    uv run python scripts/render_writeup.py --check  # fails if WRITEUP.md differs from a fresh render

Each number in the write-up is a placeholder such as {{kaz_latest_completeness}} in the template. NUMBERS below says
where each one comes from (file, row and column, or the aggregate taken over rows) and how it is printed, and
writeup/numbers.csv lists every value with that source, so any number can be traced to the stored answers behind
the table. The render fails on a placeholder without a source.
"""

from __future__ import annotations

import csv
import re
import sys
from collections.abc import Callable
from functools import cache
from pathlib import Path

from cayll.server import ROOT

DERIVED = ROOT / "data" / "derived"
TEMPLATE = ROOT / "writeup" / "WRITEUP.template.md"
OUTPUT = ROOT / "WRITEUP.md"
LOG = ROOT / "writeup" / "numbers.csv"


@cache
def table(name: str) -> tuple[dict[str, str], ...]:
    with (DERIVED / name).open(newline="") as handle:
        return tuple(csv.DictReader(handle))


def one(name: str, column: str, **where: str) -> tuple[float, str]:
    rows = [r for r in table(name) if all(r[k] == v for k, v in where.items())]
    if len(rows) != 1:
        raise ValueError(f"{name} {where}: {len(rows)} rows, expected 1")
    keys = ", ".join(f"{k}={v}" for k, v in where.items())
    return float(rows[0][column]), f"{name}: {keys}; column {column}"


def agg(name: str, column: str, func: Callable, label: str, where: Callable) -> tuple[float, str]:
    values = [float(r[column]) for r in table(name) if where(r) and r[column] != ""]
    return func(values), f"{name}: {label}; column {column}"


def pct(v: float, digits: int = 1) -> str:
    return f"{v * 100:.{digits}f}%"


def pct0(v: float) -> str:
    return pct(v, 0)


def r2(v: float) -> str:
    return f"{v:.2f}"


def r3(v: float) -> str:
    return f"{v:.3f}"


def n0(v: float) -> str:
    return f"{v:,.0f}"


def n0abs(v: float) -> str:
    return f"{abs(v):,.0f}"


def n1(v: float) -> str:
    return f"{v:,.1f}"


C = ["KAZ", "KGZ", "TJK", "TKM", "UZB"]
NUMBERS: dict[str, tuple[Callable[[], tuple[float, str]], Callable[[float], str]]] = {}


def add(key: str, getter: Callable[[], tuple[float, str]], fmt: Callable[[float], str]) -> None:
    NUMBERS[key] = (getter, fmt)


Q, QY = "quality_by_window.csv", "quality_by_year.csv"
for c in C:
    k = c.lower()
    for w in ("early", "latest"):
        add(f"{k}_{w}_completeness", lambda c=c, w=w: one(Q, "completeness", iso3=c, window=w, sex="ALL"), r2)
        add(f"{k}_{w}_illdef", lambda c=c, w=w: one(Q, "ill_defined_share", iso3=c, window=w, sex="ALL"), pct)
        add(f"{k}_{w}_years", lambda c=c, w=w: (0.0, ""), str)  # replaced below
add("max_unspecified", lambda: agg(Q, "unspecified_age_share", max, "maximum over all windows, sex=ALL",
                                   lambda r: r["sex"] == "ALL"), pct)  # fmt: skip
add("kgz_2008_completeness", lambda: one(QY, "completeness", iso3="KGZ", year="2008", sex="ALL"), r2)
add("kgz_2023_completeness", lambda: one(QY, "completeness", iso3="KGZ", year="2023", sex="ALL"), r2)
add("kgz_2019_registered", lambda: one(QY, "registered_deaths", iso3="KGZ", year="2019", sex="ALL"), n0)
add("kgz_2019_wpp", lambda: one(QY, "wpp_deaths", iso3="KGZ", year="2019", sex="ALL"), n0)

N = "posthoc_nervous_system.csv"
add("kaz_g_2004", lambda: one(N, "nervous_g00_g99_share", iso3="KAZ", year="2004", sex="ALL"), pct)
add("kaz_g_2024", lambda: one(N, "nervous_g00_g99_share", iso3="KAZ", year="2024", sex="ALL"), pct)
add("kaz_g93_2013", lambda: one(N, "g93_share", iso3="KAZ", year="2013", sex="ALL"), pct)
add("kaz_g93_2024", lambda: one(N, "g93_share", iso3="KAZ", year="2024", sex="ALL"), pct)
add("kaz_g93_deaths_2024", lambda: one(N, "g93", iso3="KAZ", year="2024", sex="ALL"), n0)
add("kaz_circ_2004", lambda: one(N, "circulatory_share", iso3="KAZ", year="2004", sex="ALL"), pct)
add("kaz_circ_2024", lambda: one(N, "circulatory_share", iso3="KAZ", year="2024", sex="ALL"), pct)
add("others_g_max", lambda: agg(N, "nervous_g00_g99_share", max, "maximum over KGZ, TJK, TKM and UZB, sex=ALL, "
                                "leaving out UZB 2022", lambda r: r["sex"] == "ALL" and r["iso3"] != "KAZ"
                                and not (r["iso3"] == "UZB" and r["year"] == "2022")), pct)  # fmt: skip
add("uzb_g_2022", lambda: one(N, "nervous_g00_g99_share", iso3="UZB", year="2022", sex="ALL"), pct)

Y = "yll_who_ghe_by_window.csv"
for c in C:
    k = c.lower()
    for w in ("early", "latest"):
        add(f"{k}_{w}_asr", lambda c=c, w=w: one(Y, "standardised_rate", iso3=c, window=w, sex="ALL",
                                                group="all_causes"), n0)  # fmt: skip
        add(f"{k}_{w}_ypd", lambda c=c, w=w: one(Y, "yll_per_death", iso3=c, window=w, sex="ALL",
                                                group="all_causes"), n1)  # fmt: skip
for c, w, g in [("KGZ", "early", "respiratory"), ("TJK", "early", "respiratory"), ("TKM", "early", "respiratory"),
                ("UZB", "early", "respiratory"), ("KAZ", "early", "respiratory"), ("KAZ", "early", "ihd"),
                ("TJK", "early", "infectious"), ("TKM", "early", "infectious"), ("UZB", "early", "infectious"),
                ("KAZ", "latest", "all_other"), ("KGZ", "latest", "ihd"), ("KGZ", "latest", "perinatal"),
                ("TJK", "latest", "other_circulatory"), ("TKM", "latest", "ill_defined"),
                ("UZB", "latest", "other_circulatory"), ("UZB", "latest", "ihd"),
                ("TKM", "latest", "ihd")]:  # fmt: skip
    add(f"{c.lower()}_{w}_share_{g}", lambda c=c, w=w, g=g: one(Y, "share_of_yll", iso3=c, window=w, sex="ALL",
                                                                 group=g), pct)  # fmt: skip

W = "section7_within.csv"
for c, g in [(c, g) for c in C for g in ("all_causes", "respiratory", "infectious", "ihd", "cerebrovascular",
                                          "other_circulatory", "perinatal", "neoplasms", "homicide", "digestive",
                                          "diabetes", "ill_defined", "all_other")]:  # fmt: skip
    add(f"{c.lower()}_ratio_{g}", lambda c=c, g=g: one(W, "rate_ratio", iso3=c, sex="ALL", group=g), r2)
add("uzb_other_circ_latest_rate", lambda: one(W, "latest_rate", iso3="UZB", sex="ALL", group="other_circulatory"), n0)
add("uzb_ihd_latest_rate", lambda: one(W, "latest_rate", iso3="UZB", sex="ALL", group="ihd"), n0)

B = "section7_between.csv"
for c in ("KAZ", "TKM", "UZB"):
    for g in ("all_causes", "ihd", "transport", "suicide", "other_circulatory", "digestive", "perinatal"):
        add(f"{c.lower()}_between_{g}", lambda c=c, g=g: one(B, "standardised_rate", iso3=c, sex="ALL", group=g), n0)

S = "sdr_ratios.csv"
for c in C:
    for w in ("early", "latest"):
        for m, label in (("HFAMDB_113", "all"), ("HFAMDB_275", "circ"), ("HFAMDB_377", "ext"), ("HFAMDB_782", "ill")):
            add(f"{c.lower()}_sdr_{label}_{w}", lambda c=c, w=w, m=m: one(S, "ratio_to_who_euro", measure=m, iso3=c,
                                                                          window=w), r2)  # fmt: skip

G, GS = "gbd_comparison.csv", "gbd_comparison_spearman.csv"
for c in C:
    for w in ("early", "latest"):
        add(f"{c.lower()}_gbd_all_{w}", lambda c=c, w=w: one(G, "ratio", iso3=c, window=w, group="all_causes"), r2)
add("gbd_rho_min", lambda: agg(GS, "spearman", min, "minimum over countries and windows", lambda r: True), r2)
add("gbd_rho_max", lambda: agg(GS, "spearman", max, "maximum over countries and windows", lambda r: True), r2)
add("gbd_othercirc_min", lambda: agg(G, "ratio", min, "minimum over group=other_circulatory",
                                     lambda r: r["group"] == "other_circulatory"), r2)  # fmt: skip
add("gbd_othercirc_max", lambda: agg(G, "ratio", max, "maximum over group=other_circulatory",
                                     lambda r: r["group"] == "other_circulatory"), r2)  # fmt: skip
add("kaz_gbd_ihd_latest", lambda: one(G, "ratio", iso3="KAZ", window="latest", group="ihd"), r2)
add("kaz_gbd_covid_latest", lambda: one(G, "ratio", iso3="KAZ", window="latest", group="covid"), r2)
add("kgz_gbd_covid_latest", lambda: one(G, "ratio", iso3="KGZ", window="latest", group="covid"), r2)
add("tjk_gbd_perinatal_latest", lambda: one(G, "ratio", iso3="TJK", window="latest", group="perinatal"), r2)
add("uzb_gbd_perinatal_latest", lambda: one(G, "ratio", iso3="UZB", window="latest", group="perinatal"), r2)

R, D = "section9_rank_correlations.csv", "section9_differences.csv"
for name in ("gbd_life_table", "pre_pandemic", "ill_defined_spread"):
    add(f"rho_{name}_min", lambda name=name: agg(R, "spearman", min, f"minimum over sensitivity={name}",
                                                 lambda r: r["sensitivity"] == name), r3)  # fmt: skip
add("tkm_spread_cereb_main", lambda: one(D, "main", sensitivity="ill_defined_spread", kind="sign of rate change",
                                         iso3="TKM", sex="ALL", group="cerebrovascular"), n0abs)  # fmt: skip
add("tkm_spread_cereb_sens", lambda: one(D, "sensitivity_value", sensitivity="ill_defined_spread",
                                         kind="sign of rate change", iso3="TKM", sex="ALL",
                                         group="cerebrovascular"), n0)  # fmt: skip
add("uzb_prepandemic_suicide_main", lambda: one(D, "main", sensitivity="pre_pandemic", kind="sign of rate change",
                                                iso3="UZB", sex="ALL", group="suicide"), n0abs)  # fmt: skip
add("uzb_prepandemic_suicide_sens", lambda: one(D, "sensitivity_value", sensitivity="pre_pandemic",
                                                kind="sign of rate change", iso3="UZB", sex="ALL",
                                                group="suicide"), n1)  # fmt: skip


def manifest_rows() -> tuple[float, str]:
    with (ROOT / "data" / "manifest.csv").open(newline="") as handle:
        return float(sum(1 for _ in csv.DictReader(handle))), "data/manifest.csv: number of rows (stored answers)"


add("manifest_rows", manifest_rows, n0)

# Window years are text, taken from the quality table.
YEARS_TEXT = {(r["iso3"], r["window"]): r["years"] for r in table(Q) if r["sex"] == "ALL"}


def russian(value: str) -> str:
    """Russian number style: a space between thousands and a decimal comma (19.1% -> 19,1%, 33,381 -> 33 381)."""
    if not re.fullmatch(r"-?[\d,]+(\.\d+)?%?", value):
        return value
    return value.replace(",", "\u00a0").replace(".", ",")


def render(template_path: Path, style: Callable[[str], str] = str) -> tuple[str, list[dict[str, str]]]:
    template = template_path.read_text()
    used = set(re.findall(r"\{\{([a-z0-9_]+)\}\}", template))
    log = []
    values: dict[str, str] = {}
    for key in sorted(used):
        match = re.fullmatch(r"([a-z]{3})_(early|latest)_years", key)
        if match:
            values[key] = YEARS_TEXT[(match.group(1).upper(), match.group(2))]
            log.append({"key": key, "value": values[key], "source": f"{Q}: iso3, window, sex=ALL; column years"})
            continue
        if key not in NUMBERS:
            raise SystemExit(f"placeholder {{{{{key}}}}} has no source in NUMBERS")
        getter, fmt = NUMBERS[key]
        raw, source = getter()
        values[key] = style(fmt(raw))
        log.append({"key": key, "value": fmt(raw), "raw": repr(raw), "source": source})
    text = re.sub(r"\{\{([a-z0-9_]+)\}\}", lambda m: values[m.group(1)], template)
    return text, log


DOCUMENTS = [
    (TEMPLATE, OUTPUT, str),
    (ROOT / "writeup" / "SUMMARY.ru.template.md", ROOT / "writeup" / "SUMMARY.ru.md", russian),
]


def main() -> None:
    logs: dict[str, dict[str, str]] = {}
    for template, output, style in DOCUMENTS:
        text, log = render(template, style)
        logs.update({row["key"]: row for row in log})
        name = output.relative_to(ROOT)
        if "--check" in sys.argv:
            if output.read_text() != text:
                raise SystemExit(f"{name} differs from a fresh render; run scripts/render_writeup.py")
            print(f"{name} matches the tables ({len(log)} numbers)")
        else:
            output.write_text(text)
            print(f"wrote {name} with {len(log)} numbers")
    if "--check" not in sys.argv:
        with LOG.open("w", newline="") as handle:
            writer = csv.DictWriter(handle, fieldnames=["key", "value", "raw", "source"])
            writer.writeheader()
            writer.writerows(sorted(logs.values(), key=lambda r: r["key"]))


if __name__ == "__main__":
    main()
