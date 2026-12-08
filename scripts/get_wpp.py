"""Download UN World Population Prospects 2024 files and keep the five countries for 1991-2024.

Usage: uv run python scripts/get_wpp.py

Writes data/wpp/population_age5.csv (1 July population by sex and five-year age group, thousands) and
data/wpp/deaths_age5.csv (deaths by sex and five-year age group, thousands, summed from single ages), plus
data/wpp/SOURCE.md with the files' URLs, Last-Modified dates and SHA-256. WPP 2024 is licensed CC BY 3.0 IGO.
2024 values come from the medium-variant projection files.
"""

from __future__ import annotations

import csv
import gzip
import hashlib
import io
from pathlib import Path

import httpx

BASE = "https://population.un.org/wpp/assets/Excel%20Files/1_Indicator%20(Standard)/CSV_FILES/"
FILES = {
    "population": "WPP2024_PopulationByAge5GroupSex_Medium.csv.gz",
    "deaths_estimates": "WPP2024_DeathsBySingleAgeSex_Medium_1950-2023.csv.gz",
    "deaths_projections": "WPP2024_DeathsBySingleAgeSex_Medium_2024-2100.csv.gz",
}
ISO3 = {"KAZ", "KGZ", "TJK", "TKM", "UZB"}
YEARS = range(1991, 2025)
ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "data" / "wpp"
CACHE = ROOT / "data" / "raw" / "wpp"


def fetch(name: str) -> tuple[bytes, dict[str, str]]:
    path = CACHE / name
    meta_path = CACHE / f"{name}.headers"
    if path.exists() and meta_path.exists():
        return path.read_bytes(), dict(
            line.split(": ", 1) for line in meta_path.read_text().splitlines() if ": " in line
        )
    with httpx.Client(
        timeout=600, follow_redirects=True, headers={"User-Agent": "central-asia-yll (research)"}
    ) as client:
        response = client.get(BASE + name)
        response.raise_for_status()
    CACHE.mkdir(parents=True, exist_ok=True)
    path.write_bytes(response.content)
    headers = {"Last-Modified": response.headers.get("last-modified", ""), "URL": str(response.url)}
    meta_path.write_text("\n".join(f"{k}: {v}" for k, v in headers.items()))
    return response.content, headers


def rows(data: bytes):
    with gzip.open(io.BytesIO(data), "rt", encoding="utf-8-sig") as handle:
        for row in csv.DictReader(handle):
            if row.get("ISO3_code") in ISO3 and row.get("Time") and int(row["Time"]) in YEARS:
                yield row


def age5(age: int) -> str:
    if age >= 100:
        return "100+"
    low = age - age % 5
    return f"{low}-{low + 4}"


def main() -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    sources = []
    data, headers = fetch(FILES["population"])
    sources.append((FILES["population"], headers, hashlib.sha256(data).hexdigest()))
    with (OUT / "population_age5.csv").open("w", newline="") as handle:
        writer = csv.writer(handle)
        writer.writerow(["iso3", "year", "age_group", "age_start", "male", "female", "total"])
        for row in rows(data):
            writer.writerow(
                [
                    row["ISO3_code"],
                    row["Time"],
                    row["AgeGrp"],
                    row["AgeGrpStart"],
                    row["PopMale"],
                    row["PopFemale"],
                    row["PopTotal"],
                ]
            )
    sums: dict[tuple[str, int, str], list[float]] = {}
    for key in ("deaths_estimates", "deaths_projections"):
        data, headers = fetch(FILES[key])
        sources.append((FILES[key], headers, hashlib.sha256(data).hexdigest()))
        for row in rows(data):
            age = int(row["AgeGrpStart"])
            group = (row["ISO3_code"], int(row["Time"]), age5(age))
            acc = sums.setdefault(group, [0.0, 0.0, 0.0])
            acc[0] += float(row["DeathMale"])
            acc[1] += float(row["DeathFemale"])
            acc[2] += float(row["DeathTotal"])
    with (OUT / "deaths_age5.csv").open("w", newline="") as handle:
        writer = csv.writer(handle)
        writer.writerow(["iso3", "year", "age_group", "age_start", "male", "female", "total"])
        for (iso3, year, group), (male, female, total) in sorted(
            sums.items(), key=lambda kv: (kv[0][0], kv[0][1], int(kv[0][2].split("-")[0].rstrip("+")))
        ):
            writer.writerow(
                [
                    iso3,
                    year,
                    group,
                    int(group.split("-")[0].rstrip("+")),
                    f"{male:.6f}",
                    f"{female:.6f}",
                    f"{total:.6f}",
                ]
            )
    lines = [
        "# UN World Population Prospects 2024 subset",
        "",
        "Kazakhstan, Kyrgyzstan, Tajikistan, Turkmenistan and Uzbekistan, 1991-2024, medium variant; values in thousands.",
        "Values for 2024 are projections.",
        "",
        "Source: United Nations, Department of Economic and Social Affairs, Population Division (2024). World Population Prospects 2024, Online Edition.",
        "Licence: Creative Commons CC BY 3.0 IGO (http://creativecommons.org/licenses/by/3.0/igo/), as stated in the WPP 2024 files.",
        "",
        "| File | Last-Modified | SHA-256 |",
        "|---|---|---|",
    ]
    lines += [f"| {BASE}{name} | {h.get('Last-Modified', '')} | {sha} |" for name, h, sha in sources]
    lines += [
        "",
        "deaths_age5.csv sums WPP's single-age deaths into five-year groups; population_age5.csv is WPP's own five-year file.",
    ]
    (OUT / "SOURCE.md").write_text("\n".join(lines) + "\n")
    print("wrote", OUT)


if __name__ == "__main__":
    main()
