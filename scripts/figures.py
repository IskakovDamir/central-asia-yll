"""Figures for WRITEUP.md, drawn only from the tables in data/derived/ (each figure names its table).

Usage: uv run python scripts/figures.py   (needs the "figures" extra: uv pip install -e ".[figures]")

Colours follow a validated categorical palette (five countries, slots 1-5, checked for colour-vision deficiency on
2026-12-08); lines carry direct labels, so no country is told apart by colour alone, and every value is also in the
table each figure is drawn from. Writes figures/fig1_completeness.png ... figures/fig6_gbd_ratio.png.
"""

from __future__ import annotations

import csv
import math
from collections import defaultdict

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.colors import LinearSegmentedColormap, LogNorm

from cayll.server import ROOT
from cayll.years import COUNTRIES

DERIVED = ROOT / "data" / "derived"
OUT = ROOT / "figures"
SURFACE, INK, INK2, MUTED, GRID, AXIS = "#fcfcfb", "#0b0b0b", "#52514e", "#898781", "#e1e0d9", "#c3c2b7"
SERIES = ["#2a78d6", "#eb6834", "#1baf7a", "#eda100", "#e87ba4"]
COLOR = dict(zip(COUNTRIES, SERIES, strict=True))
EARLY, LATEST = SERIES[0], SERIES[1]

plt.rcParams.update(
    {
        "font.family": ["Helvetica Neue", "Helvetica", "Arial", "DejaVu Sans"],
        "font.size": 9,
        "axes.facecolor": SURFACE,
        "figure.facecolor": SURFACE,
        "axes.edgecolor": AXIS,
        "axes.linewidth": 0.6,
        "axes.labelcolor": INK2,
        "axes.titlesize": 10,
        "axes.titleweight": "bold",
        "axes.titlecolor": INK,
        "axes.titlelocation": "left",
        "xtick.color": MUTED,
        "ytick.color": MUTED,
        "xtick.labelcolor": INK2,
        "ytick.labelcolor": INK2,
        "axes.grid": True,
        "grid.color": GRID,
        "grid.linewidth": 0.5,
        "axes.spines.top": False,
        "axes.spines.right": False,
        "legend.frameon": False,
        "legend.fontsize": 8,
    }
)


def read(name: str) -> list[dict[str, str]]:
    with (DERIVED / name).open(newline="") as handle:
        return list(csv.DictReader(handle))


def save(fig, name: str, source: str) -> None:
    fig.supxlabel(f"Source table: data/derived/{source}", x=0.01, ha="left", color=MUTED, fontsize=7)
    OUT.mkdir(exist_ok=True)
    fig.savefig(OUT / name, dpi=200)
    plt.close(fig)


def year_lines(rows, column, title, ylabel, thresholds, name, source, ylim):
    """One line per country over the years with data; gaps where years are missing; direct labels at the end."""
    fig, ax = plt.subplots(figsize=(7.2, 4.0), layout="constrained")
    series = defaultdict(dict)
    for r in rows:
        if r["sex"] == "ALL" and r[column]:
            series[r["iso3"]][int(r["year"])] = float(r[column])
    for iso3 in COUNTRIES:
        years = sorted(series[iso3])
        runs, run = [], [years[0]]
        for y in years[1:]:
            if y == run[-1] + 1:
                run.append(y)
            else:
                runs.append(run)
                run = [y]
        runs.append(run)
        for i, run in enumerate(runs):
            ax.plot(run, [series[iso3][y] for y in run], color=COLOR[iso3], lw=2, label=iso3 if i == 0 else None)
        last = years[-1]
        ax.annotate(iso3, (last, series[iso3][last]), xytext=(4, 0), textcoords="offset points", color=INK2,
                    fontsize=8, va="center")  # fmt: skip
    for value, text in thresholds:
        ax.axhline(value, color=MUTED, lw=0.8, ls=(0, (4, 3)), zorder=0)
        ax.annotate(text, (1990.6, value), xytext=(0, 3), textcoords="offset points", color=MUTED, fontsize=7)
    ax.set_xlim(1990, 2026.5)
    ax.set_ylim(*ylim)
    ax.set_title(title)
    ax.set_ylabel(ylabel)
    ax.legend(ncol=5, loc="upper right", bbox_to_anchor=(1, 1.13))
    save(fig, name, source)


def fig_kazakhstan() -> None:
    rows = [r for r in read("posthoc_nervous_system.csv") if r["iso3"] == "KAZ" and r["sex"] == "ALL"]
    fig, ax = plt.subplots(figsize=(7.2, 3.8), layout="constrained")
    years = [int(r["year"]) for r in rows]
    spec = [
        ("circulatory_share", "Circulatory diseases (I00-I99)", SERIES[0]),
        ("nervous_g00_g99_share", "Nervous system (G00-G99)", SERIES[1]),
        ("g93_share", "of which G93, other disorders of brain", SERIES[2]),
    ]
    for column, label, color in spec:
        pts = [(y, float(r[column])) for y, r in zip(years, rows, strict=True) if r[column]]
        ax.plot([p[0] for p in pts], [p[1] for p in pts], color=color, lw=2, marker="o", ms=3.5, label=label)
        ax.annotate(f"{pts[-1][1]:.0%}", pts[-1], xytext=(5, 0), textcoords="offset points", color=INK2,
                    fontsize=8, va="center")  # fmt: skip
        ax.annotate(f"{pts[0][1]:.0%}", pts[0], xytext=(-5, 0), textcoords="offset points", color=INK2,
                    fontsize=8, va="center", ha="right")  # fmt: skip
    ax.axvline(2012.5, color=MUTED, lw=0.8, ls=(0, (4, 3)), zorder=0)
    ax.annotate("condensed list 101 | detailed ICD-10 codes", (2012.5, 0.56), ha="center", color=MUTED, fontsize=7)
    ax.set_xlim(2002.5, 2025.8)
    ax.set_ylim(0, 0.6)
    ax.yaxis.set_major_formatter(matplotlib.ticker.PercentFormatter(1.0, decimals=0))
    ax.set_title("Kazakhstan: share of registered deaths, both sexes, 2004-2024")
    ax.legend(loc="upper right", bbox_to_anchor=(1, 0.95))
    save(fig, "fig3_kazakhstan_coding.png", "posthoc_nervous_system.csv")


DISPLAY = [
    ("Circulatory", ("ihd", "cerebrovascular", "other_circulatory")),
    ("Neoplasms", ("neoplasms",)),
    ("Respiratory", ("respiratory",)),
    ("Digestive", ("digestive",)),
    ("Infectious and parasitic", ("infectious",)),
    ("Injuries", ("transport", "suicide", "homicide", "other_external")),
    ("Maternal, perinatal, congenital", ("maternal", "perinatal", "congenital")),
    ("Ill-defined", ("ill_defined",)),
    ("COVID-19", ("covid",)),
    ("All other", ("diabetes", "other_endocrine", "all_other")),
]


def fig_shares() -> None:
    rows = [r for r in read("yll_who_ghe_by_window.csv") if r["sex"] == "ALL" and r["window"] in ("early", "latest")]
    share = {(r["iso3"], r["window"], r["group"]): float(r["share_of_yll"] or 0) for r in rows}
    years = {(r["iso3"], r["window"]): r["years"] for r in rows}
    fig, axes = plt.subplots(1, 5, figsize=(11, 4.4), sharey=True, sharex=True, layout="constrained")
    labels = [d[0] for d in DISPLAY]
    for ax, iso3 in zip(axes, COUNTRIES, strict=True):
        for i, (_, groups) in enumerate(DISPLAY):
            e = sum(share[(iso3, "early", g)] for g in groups)
            late = sum(share[(iso3, "latest", g)] for g in groups)
            ax.plot([e, late], [i, i], color=AXIS, lw=1.2, zorder=1)
            ax.scatter([e], [i], color=EARLY, s=26, zorder=2, edgecolors=SURFACE, linewidths=1)
            ax.scatter([late], [i], color=LATEST, s=26, zorder=3, edgecolors=SURFACE, linewidths=1)
        ax.set_title(f"{iso3}\n{years[(iso3, 'early')]} vs {years[(iso3, 'latest')]}", fontsize=9)
        ax.xaxis.set_major_formatter(matplotlib.ticker.PercentFormatter(1.0, decimals=0))
        ax.set_xlim(0, 0.62)
        ax.grid(axis="y", visible=False)
    axes[0].set_yticks(range(len(labels)), labels)
    axes[0].invert_yaxis()
    handles = [
        plt.Line2D([], [], marker="o", ls="", color=EARLY, label="early window (1991-1995)"),
        plt.Line2D([], [], marker="o", ls="", color=LATEST, label="latest window"),
    ]
    fig.legend(handles=handles, loc="outside upper right", ncol=2)
    fig.suptitle("Share of years of life lost by cause group, both sexes (WHO GHE loss function)", x=0.01,
                 ha="left", fontsize=10, fontweight="bold", color=INK)  # fmt: skip
    save(fig, "fig4_yll_shares.png", "yll_who_ghe_by_window.csv")


def fig_sdr() -> None:
    rows = read("sdr_ratios.csv")
    measures = [("HFAMDB_113", "All causes"), ("HFAMDB_275", "Circulatory diseases"),
                ("HFAMDB_377", "External causes"), ("HFAMDB_782", "Ill-defined causes")]  # fmt: skip
    ratio = {(r["measure"], r["iso3"], r["window"]): r["ratio_to_who_euro"] for r in rows}
    latest_years = {r["iso3"]: r["window_years"] for r in rows if r["window"] == "latest"}
    fig, axes = plt.subplots(1, 4, figsize=(11, 3.4), sharey=True, layout="constrained")
    for ax, (code, title) in zip(axes, measures, strict=True):
        for i, iso3 in enumerate(COUNTRIES):
            e, late = ratio[(code, iso3, "early")], ratio[(code, iso3, "latest")]
            if e and late:
                ax.plot([float(e), float(late)], [i, i], color=AXIS, lw=1.2, zorder=1)
            if e:
                ax.scatter([float(e)], [i], color=EARLY, s=26, zorder=2, edgecolors=SURFACE, linewidths=1)
            if late:
                ax.scatter([float(late)], [i], color=LATEST, s=26, zorder=3, edgecolors=SURFACE, linewidths=1)
        ax.axvline(1, color=INK2, lw=0.8, zorder=0)
        ax.set_xscale("log")
        ax.set_xlim(0.15, 6)
        ax.set_xticks([0.25, 0.5, 1, 2, 4], ["0.25", "0.5", "1", "2", "4"])
        ax.minorticks_off()
        ax.set_title(title, fontsize=9)
        ax.grid(axis="y", visible=False)
    axes[0].set_yticks(range(5), [f"{c} ({latest_years[c]})" for c in COUNTRIES])
    axes[0].invert_yaxis()
    handles = [
        plt.Line2D([], [], marker="o", ls="", color=EARLY, label="1991-1995"),
        plt.Line2D([], [], marker="o", ls="", color=LATEST, label="latest years in HFA-MDB (in brackets)"),
    ]
    fig.legend(handles=handles, loc="outside upper right", ncol=2)
    fig.suptitle("Age-standardised death rate as a ratio to the WHO European Region (1 = equal), both sexes",
                 x=0.01, ha="left", fontsize=10, fontweight="bold", color=INK)  # fmt: skip
    save(fig, "fig5_sdr_ratio.png", "sdr_ratios.csv")


GBD_LABELS = {
    "neoplasms": "Neoplasms", "diabetes": "Diabetes", "ihd": "Ischaemic heart disease",
    "cerebrovascular": "Cerebrovascular", "other_circulatory": "Other circulatory", "respiratory": "Respiratory",
    "digestive": "Digestive", "maternal": "Maternal", "perinatal": "Perinatal", "congenital": "Congenital",
    "transport": "Transport injuries", "suicide": "Suicide", "homicide": "Homicide", "covid": "COVID-19",
    "all_causes": "All causes",
}  # fmt: skip


def fig_gbd() -> None:
    rows = read("gbd_comparison.csv")
    cmap = LinearSegmentedColormap.from_list("div", ["#1c5cab", "#86b6ef", "#f0efec", "#ee8a87", "#b8302f"])
    norm = LogNorm(vmin=0.25, vmax=4)
    groups = list(GBD_LABELS)
    fig, axes = plt.subplots(1, 2, figsize=(10.5, 6.0), layout="constrained")
    for ax, window in zip(axes, ("early", "latest"), strict=True):
        cells = {(r["group"], r["iso3"]): r for r in rows if r["window"] == window}
        grid = []
        for g in groups:
            line = []
            for iso3 in COUNTRIES:
                value = cells[(g, iso3)]["ratio"]
                line.append(float(value) if value and float(value) > 0 else math.nan)
            grid.append(line)
        clipped = [[min(max(v, 0.25), 4) if not math.isnan(v) else math.nan for v in line] for line in grid]
        im = ax.imshow(clipped, cmap=cmap, norm=norm, aspect="auto")
        for i, g in enumerate(groups):
            for j, iso3 in enumerate(COUNTRIES):
                r = cells[(g, iso3)]
                # No ratio when GBD has no YLL either (COVID-19 before 2020); "0" when only GBD has YLL.
                text = "none" if not r["ratio"] else ("0" if float(r["ratio"]) == 0 else f"{float(r['ratio']):.2f}")
                if g == "covid" and window == "early":
                    text = ""
                ax.text(j, i, text, ha="center", va="center", fontsize=7.5, color=INK)
        ax.set_xticks(range(5), [f"{c}\n{cells[('all_causes', c)]['years']}" for c in COUNTRIES], fontsize=7)
        ax.set_yticks(range(len(groups)), [GBD_LABELS[g] for g in groups])
        ax.tick_params(length=0)
        ax.grid(False)
        for spine in ax.spines.values():
            spine.set_visible(False)
        ax.set_title("Early window" if window == "early" else "Latest window", fontsize=9)
        if window == "latest":
            ax.set_yticklabels([])
    bar = fig.colorbar(im, ax=axes, shrink=0.6, ticks=[0.25, 0.5, 0.67, 1, 1.5, 2, 4])
    bar.ax.set_yticklabels(["0.25 or less", "0.5", "0.67", "1", "1.5", "2", "4 or more"])
    bar.ax.yaxis.set_minor_locator(matplotlib.ticker.NullLocator())
    bar.outline.set_visible(False)
    fig.suptitle("Registered-death YLL divided by GBD 2023 YLL, both sexes (GBD life table on both sides)",
                 x=0.01, ha="left", fontsize=10, fontweight="bold", color=INK)  # fmt: skip
    save(fig, "fig6_gbd_ratio.png", "gbd_comparison.csv. Source: Institute for Health Metrics and Evaluation. "
         "Used with permission. All rights reserved.")  # fmt: skip


def main() -> None:
    quality = read("quality_by_year.csv")
    year_lines(quality, "completeness", "Registered deaths as a share of UN WPP 2024 estimated deaths, both sexes",
               "registered / estimated deaths", [(0.9, "0.90: high"), (0.8, "0.80: below this, low")],
               "fig1_completeness.png", "quality_by_year.csv", (0.45, 1.08))  # fmt: skip
    year_lines(quality, "ill_defined_share", "Share of registered deaths with ill-defined causes, both sexes",
               "share of deaths", [(0.1, "0.10: caveat"), (0.2, "0.20: broad groups only")],
               "fig2_ill_defined.png", "quality_by_year.csv", (0, 0.26))  # fmt: skip
    fig_kazakhstan()
    fig_shares()
    fig_sdr()
    fig_gbd()
    print(sorted(p.name for p in OUT.glob("*.png")))


if __name__ == "__main__":
    main()
