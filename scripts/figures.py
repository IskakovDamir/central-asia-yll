"""Figures for WRITEUP.md, drawn only from the tables in data/derived/ (each figure names its data and its table).

Usage: uv run python scripts/figures.py   (needs the "figures" extra: uv pip install -e ".[figures]")

Colours follow a validated categorical palette (five countries, slots 1-5, checked for colour-vision deficiency on
2026-12-08); lines carry direct labels, so no country is told apart by colour alone, and every value is also in the
table each figure is drawn from. In the dot figures the early window is a ring and the latest window a dot, so that
neither hides the other where they coincide. A label is moved until it lies on no line: the name at the end of a
line steps up or down, and the names of the thresholds stand in the right margin. Writes
figures/fig1_completeness.png ... figures/fig6_gbd_ratio.png.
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
EARLY, LATEST, BETWEEN = SERIES[0], SERIES[1], SERIES[2]
WMD = "WHO Mortality Database, registered deaths read through who-europe-mcp"
WPP = "UN World Population Prospects 2024"
HFA = "WHO Regional Office for Europe, European mortality database (HFA-MDB)"
IHME = "Source: Institute for Health Metrics and Evaluation. Used with permission. All rights reserved."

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


def save(fig, name: str, data: str, tables: str, note: str = "") -> None:
    """Write a figure with a footer that names the data source and the table it is drawn from."""
    footer = f"Data: {data}.\nTable: data/derived/{tables}" + (f"\n{note}" if note else "")
    fig.supxlabel(footer, x=0.01, ha="left", color=MUTED, fontsize=7)
    OUT.mkdir(exist_ok=True)
    fig.savefig(OUT / name, dpi=200)
    plt.close(fig)


def early_and_latest(ax, early: float | None, latest: float | None, y: float, few_years: bool = False) -> None:
    """A ring for the early window and a dot for the latest one, joined by a line; both show where they coincide.

    A latest value that rests on fewer than three years is an open square in place of the dot.
    """
    if early is not None and latest is not None:
        ax.plot([early, latest], [y, y], color=AXIS, lw=1.2, zorder=1)
    if early is not None:
        ax.scatter([early], [y], s=48, zorder=2, facecolors=SURFACE, edgecolors=EARLY, linewidths=1.6)
    if latest is not None and few_years:
        ax.scatter([latest], [y], s=30, zorder=3, marker="s", facecolors=SURFACE, edgecolors=LATEST, linewidths=1.6)
    elif latest is not None:
        ax.scatter([latest], [y], s=16, zorder=3, color=LATEST)


WINDOW_HANDLES = [
    plt.Line2D([], [], marker="o", ls="", mfc=SURFACE, mec=EARLY, mew=1.6, ms=7),
    plt.Line2D([], [], marker="o", ls="", color=LATEST, ms=4.5),
]
FEW_YEARS_HANDLE = plt.Line2D([], [], marker="s", ls="", mfc=SURFACE, mec=LATEST, mew=1.6, ms=5.5)
MIN_YEARS = 3  # rule 3 of plan section 6


def value_at(series: dict[int, float], x: float) -> float | None:
    """A yearly series read at ``x`` along its drawn line; None where no line is drawn (outside it or in a gap)."""
    low = int(x // 1)
    if low in series and x == low:
        return series[low]
    if low in series and low + 1 in series:
        return series[low] + (series[low + 1] - series[low]) * (x - low)
    return None


def year_lines(rows, column, title, ylabel, thresholds, name, data, ylim):
    """One line per country over the years with data; gaps where years are missing; the country's name at the end."""
    fig, ax = plt.subplots(figsize=(7.6, 4.2), layout="constrained")
    series = defaultdict(dict)
    for r in rows:
        if r["sex"] == "ALL" and r[column]:
            series[r["iso3"]][int(r["year"])] = float(r[column])
    ends = {}
    for iso3, name_ in COUNTRIES.items():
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
            ax.plot(run, [series[iso3][y] for y in run], color=COLOR[iso3], lw=2, label=name_ if i == 0 else None)
        ends[iso3] = (years[-1], series[iso3][years[-1]])
    for value, text in thresholds:
        ax.axhline(value, color=MUTED, lw=0.8, ls=(0, (4, 3)), zorder=0)
        ax.annotate(text, (1, value), xycoords=ax.get_yaxis_transform(), xytext=(4, 0), textcoords="offset points",
                    color=MUTED, fontsize=7, va="center", annotation_clip=False)  # fmt: skip
    ax.set_xlim(1990, 2030)
    ax.set_xticks(range(1990, 2026, 5))
    ax.set_ylim(*ylim)
    ax.set_title(title, pad=22)
    ax.set_ylabel(ylabel)
    ax.legend(ncol=5, loc="lower left", bbox_to_anchor=(0, 1.0), borderaxespad=0.2)
    # A name stands right of the end of its line. Its box is measured once the layout is fixed, and the name steps
    # up or down by half its height until the box holds no other line, no threshold line and no other name. A name
    # that had to move is tied to the end of its line by a thin stroke.
    fig.canvas.draw()
    renderer, to_data = fig.canvas.get_renderer(), ax.transData.inverted()
    boxes: list[tuple[float, float, float, float]] = []
    for iso3, (year, value) in sorted(ends.items(), key=lambda item: item[1][1]):
        note = ax.annotate(COUNTRIES[iso3], (year, value), xytext=(5, 0), textcoords="offset points", color=INK2,
                           fontsize=8, va="center")  # fmt: skip
        extent = note.get_window_extent(renderer)
        (left, bottom), (right, top) = to_data.transform([(extent.x0, extent.y0), (extent.x1, extent.y1)])
        half = (top - bottom) / 2
        reach = 1.25 * half  # half the height of the box with a margin
        xs = [left + (right - left) * step / 40 for step in range(41)]

        def clear(y: float, iso3: str = iso3, xs: list[float] = xs, reach: float = reach) -> bool:
            lines = all(
                (other := value_at(series[c], x)) is None or abs(other - y) > reach
                for c in COUNTRIES
                if c != iso3
                for x in xs
            )
            names = all(xs[0] > b[1] or xs[-1] < b[0] or y - reach > b[3] or y + reach < b[2] for b in boxes)
            return lines and names and all(abs(y - t) > reach for t, _ in thresholds)

        steps = next(k for k in (0, 1, -1, 2, -2, 3, -3, 4, -4, 5, -5, 6, -6) if clear(value + k * half))
        y = value + steps * half
        boxes.append((left, right, y - half, y + half))
        if steps:
            note.remove()
            ax.annotate(COUNTRIES[iso3], (year, value), xytext=(left, y), textcoords="data", color=INK2, fontsize=8,
                        va="center", arrowprops={"arrowstyle": "-", "color": MUTED, "lw": 0.6, "shrinkA": 1,
                                                 "shrinkB": 2})  # fmt: skip
    save(fig, name, data, "quality_by_year.csv")


def fig_kazakhstan() -> None:
    nervous = [r for r in read("posthoc_nervous_system.csv") if r["iso3"] == "KAZ" and r["sex"] == "ALL"]
    shares = [r for r in read("posthoc_death_shares_by_year.csv") if r["iso3"] == "KAZ" and int(r["year"]) >= 2004]
    fig, ax = plt.subplots(figsize=(7.6, 4.2), layout="constrained")
    # List 101 (to 2012) holds the nervous system chapter as category 1058, which Table 8 of WHO's documentation
    # gives as G00-G98; the years with detailed codes were asked for G00-G99.
    spec = [
        ("Circulatory diseases (I00-I99)", SERIES[0], shares, "share_of_deaths", "circulatory"),
        ("Ill-defined causes (R00-R99)", SERIES[3], shares, "share_of_deaths", "ill_defined"),
        ("Nervous system (G00-G98 to 2012, G00-G99 from 2013)", SERIES[1], nervous, "nervous_g00_g99_share", None),
        ("of which G93, other disorders of brain (from 2013)", SERIES[2], nervous, "g93_share", None),
    ]
    change = 2012.5  # the last year of list 101 is 2012
    assert {r["icd_list"] for r in shares if int(r["year"]) < change} == {"101"}
    assert "101" not in {r["icd_list"] for r in shares if int(r["year"]) > change}
    for label, color, rows, column, group in spec:
        pts = [(int(r["year"]), float(r[column])) for r in rows if r[column] and group in (None, r.get("group"))]
        # The lines are broken where the cause list changes, since the two sides are not the same series.
        for i, part in enumerate(([p for p in pts if p[0] < change], [p for p in pts if p[0] > change])):
            ax.plot([p[0] for p in part], [p[1] for p in part], color=color, lw=2, marker="o", ms=3.5,
                    label=label if part and (i == 1 or not pts[-1][0] > change) else None)  # fmt: skip
        ax.annotate(f"{pts[-1][1]:.0%}", pts[-1], xytext=(5, 0), textcoords="offset points", color=INK2,
                    fontsize=8, va="center")  # fmt: skip
        if pts[0][0] > change:  # a line that starts after the change of list is labelled below its first point
            ax.annotate(f"{pts[0][1]:.0%}", pts[0], xytext=(0, -9), textcoords="offset points", color=INK2,
                        fontsize=8, va="center", ha="center")  # fmt: skip
        else:
            first_dy = 5 if group == "ill_defined" else 0
            ax.annotate(f"{pts[0][1]:.0%}", pts[0], xytext=(-5, first_dy), textcoords="offset points", color=INK2,
                        fontsize=8, va="center", ha="right")  # fmt: skip
        if group == "ill_defined":
            peak = max(pts, key=lambda p: p[1])
            ax.annotate(f"{peak[1]:.0%} in {peak[0]}", peak, xytext=(-6, 4), textcoords="offset points", color=INK2,
                        fontsize=8, ha="right")  # fmt: skip
    ax.axvline(change, color=MUTED, lw=0.8, ls=(0, (4, 3)), zorder=0)
    ax.annotate("condensed list 101", (change, 0.565), xytext=(-5, 0), textcoords="offset points", ha="right",
                color=MUTED, fontsize=7)  # fmt: skip
    ax.annotate("detailed ICD-10 codes", (change, 0.565), xytext=(5, 0), textcoords="offset points", ha="left",
                color=MUTED, fontsize=7)  # fmt: skip
    ax.set_xlim(2002.5, 2025.8)
    ax.set_ylim(-0.03, 0.6)  # room under the first point of G93 for its label
    ax.yaxis.set_major_formatter(matplotlib.ticker.PercentFormatter(1.0, decimals=0))
    ax.set_title("Kazakhstan: share of registered deaths by group of causes, both sexes, 2004-2024")
    ax.legend(loc="upper right", bbox_to_anchor=(1, 0.93))
    note = ("The lines are broken between 2012 and 2013, where the data change from the condensed list 101 to detailed "
            "ICD-10 codes.")  # fmt: skip
    save(fig, "fig3_kazakhstan_coding.png", WMD, "posthoc_death_shares_by_year.csv and posthoc_nervous_system.csv",
         note)  # fmt: skip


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
    fig, axes = plt.subplots(1, 5, figsize=(11, 4.9), sharey=True, sharex=True, layout="constrained")
    labels = [d[0] for d in DISPLAY]
    for ax, (iso3, country) in zip(axes, COUNTRIES.items(), strict=True):
        for i, (_, groups) in enumerate(DISPLAY):
            e = sum(share[(iso3, "early", g)] for g in groups)
            late = sum(share[(iso3, "latest", g)] for g in groups)
            early_and_latest(ax, e, late, i)
        ax.set_title(f"{country}\n{years[(iso3, 'early')]} and {years[(iso3, 'latest')]}", fontsize=9)
        ax.xaxis.set_major_formatter(matplotlib.ticker.PercentFormatter(1.0, decimals=0))
        ax.set_xlim(-0.02, 0.62)
        ax.set_xticks([0, 0.2, 0.4, 0.6])
        ax.set_xlabel("share of YLL", fontsize=8)
        ax.grid(axis="y", visible=False)
    axes[0].set_yticks(range(len(labels)), labels)
    axes[0].invert_yaxis()
    fig.legend(WINDOW_HANDLES, ["early window (1991-1995)", "latest window"], loc="outside upper right", ncol=2)
    fig.suptitle("Share of years of life lost by cause group, both sexes (WHO GHE loss function)", x=0.01,
                 ha="left", fontsize=10, fontweight="bold", color=INK)  # fmt: skip
    note = ("Rows join groups of the analysis: Circulatory is ischaemic heart disease, cerebrovascular disease and "
            "other circulatory diseases; Injuries is the four external groups;\nAll other is diabetes, other "
            "endocrine diseases and the residual group. COVID-19 holds U07.1 and U07.2 only.")  # fmt: skip
    save(fig, "fig4_yll_shares.png", WMD, "yll_who_ghe_by_window.csv", note)


def fig_sdr() -> None:
    rows = read("sdr_ratios.csv")
    measures = [("HFAMDB_113", "All causes"), ("HFAMDB_275", "Circulatory diseases"),
                ("HFAMDB_377", "External causes"), ("HFAMDB_782", "Ill-defined causes")]  # fmt: skip
    ratio = {(r["measure"], r["iso3"], r["window"]): r["ratio_to_who_euro"] for r in rows}
    years_used = {(r["measure"], r["iso3"], r["window"]): len(r["country_years"].split()) for r in rows}
    latest_years = {r["iso3"]: r["window_years"] for r in rows if r["window"] == "latest"}
    before = {r["iso3"]: float(r["ratio_to_who_euro"]) for r in read("posthoc_sdr_all_cause_periods.csv")
              if r["period"] == "pre_pandemic"}  # fmt: skip
    fig, axes = plt.subplots(1, 4, figsize=(11, 3.9), sharey=True, layout="constrained")
    for ax, (code, title) in zip(axes, measures, strict=True):
        for i, iso3 in enumerate(COUNTRIES):
            e, late = ratio[(code, iso3, "early")], ratio[(code, iso3, "latest")]
            few = years_used[(code, iso3, "latest")] < MIN_YEARS
            early_and_latest(ax, float(e) if e else None, float(late) if late else None, i, few_years=few)
            # Where the latest window holds pandemic years, the all-cause ratio of 2015-2019 is shown as well.
            if code == "HFAMDB_113" and int(latest_years[iso3][-4:]) >= 2020:
                ax.scatter([before[iso3]], [i], s=30, zorder=4, marker="D", facecolors=SURFACE, edgecolors=BETWEEN,
                           linewidths=1.4)  # fmt: skip
        ax.axvline(1, color=INK2, lw=0.8, zorder=0)
        ax.set_xscale("log")
        # All-cause ratios lie between 1 and 2, so that panel gets a narrower scale, named in its title.
        narrow = code == "HFAMDB_113"
        ax.set_xlim(*((0.9, 2.2) if narrow else (0.15, 6)))
        ticks = [1, 1.25, 1.5, 2] if narrow else [0.25, 0.5, 1, 2, 4]
        ax.set_xticks(ticks, [f"{t:g}" for t in ticks])
        ax.minorticks_off()
        ax.set_xlabel("ratio to the Region, log scale", fontsize=8)
        ax.set_title(f"{title} (scale 0.9 to 2.2)" if narrow else title, fontsize=9)
        ax.grid(axis="y", visible=False)
    axes[0].set_yticks(range(5), [f"{name}\n{latest_years[c]}" for c, name in COUNTRIES.items()])
    axes[0].invert_yaxis()
    handles = [*WINDOW_HANDLES, FEW_YEARS_HANDLE,
               plt.Line2D([], [], marker="D", ls="", mfc=SURFACE, mec=BETWEEN, mew=1.4, ms=5.5)]  # fmt: skip
    labels = ["1991-1995", "latest years in HFA-MDB", "latest years, two years only", "2015-2019 (all causes)"]
    drawn = {code for code, _ in measures}
    few = {(c, n) for (m, c, w), n in years_used.items() if m in drawn and w == "latest" and n < MIN_YEARS}
    assert few == {("TJK", 2)}  # the legend and the footer name Tajikistan and its two years
    fig.legend(handles, labels, loc="outside upper right", ncol=2)  # two rows, so that it stays clear of the title
    fig.suptitle("Age-standardised death rate as a ratio to the WHO European Region (1 = equal), both sexes",
                 x=0.01, ha="left", fontsize=10, fontweight="bold", color=INK)  # fmt: skip
    note = ("The latest years are written under each country. Where they include the pandemic years 2020-2021, "
            "the diamond gives the all-cause ratio of 2015-2019.\nThe open square marks Tajikistan's latest value, "
            "which rests on two years, fewer than the three that the plan asks of a window.")  # fmt: skip
    save(fig, "fig5_sdr_ratio.png", HFA, "sdr_ratios.csv and posthoc_sdr_all_cause_periods.csv", note)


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
        ticks = [f"{name}\n{cells[('all_causes', c)]['years']}" for c, name in COUNTRIES.items()]
        ax.set_xticks(range(5), ticks, fontsize=7)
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
    note = ("COVID-19 holds U07.1 and U07.2 only. 0 means that no death was registered under these codes while GBD "
            "has YLL for COVID-19; none means that neither source has YLL for it,\nas in Turkmenistan's window, which "
            f"ends in 2015. {IHME}")  # fmt: skip
    save(fig, "fig6_gbd_ratio.png", f"{WMD}, and GBD 2023 Results (IHME)", "gbd_comparison.csv", note)


def main() -> None:
    quality = read("quality_by_year.csv")
    year_lines(quality, "completeness", "Registered deaths as a share of UN WPP 2024 estimated deaths, both sexes",
               "registered / estimated deaths", [(0.9, "0.90: high"), (0.8, "0.80: below this, low")],
               "fig1_completeness.png", f"{WMD}; estimated deaths from {WPP}", (0.45, 1.08))  # fmt: skip
    year_lines(quality, "ill_defined_share", "Share of registered deaths with ill-defined causes, both sexes",
               "share of deaths", [(0.1, "0.10: caveat"), (0.2, "0.20: broad groups only")],
               "fig2_ill_defined.png", WMD, (0, 0.26))  # fmt: skip
    fig_kazakhstan()
    fig_shares()
    fig_sdr()
    fig_gbd()
    print(sorted(p.name for p in OUT.glob("*.png")))


if __name__ == "__main__":
    main()
