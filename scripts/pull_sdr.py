"""Pull WHO/Europe's age-standardised death rates (HFA-MDB) for the regional comparison (plan section 7, item 3).

Usage: uv run python scripts/pull_sdr.py

For each measure the script stores the measure's metadata and its values for the five countries and for the
WHO_EURO and CARINFONET averages, both sexes, every year from 1985. Answers are stored under data/raw/sdr/ and
listed in data/manifest.csv.
"""

from __future__ import annotations

import asyncio
from pathlib import Path

from cayll.server import Server

# Measure codes from the analysis plan, section 7, item 3.
MEASURES = {
    "HFAMDB_113": "all causes",
    "HFAMDB_275": "circulatory diseases",
    "HFAMDB_437": "ischaemic heart disease",
    "HFAMDB_146": "cerebrovascular diseases",
    "HFAMDB_634": "malignant neoplasms",
    "HFAMDB_307": "respiratory diseases",
    "HFAMDB_291": "digestive diseases",
    "HFAMDB_159": "chronic liver disease and cirrhosis",
    "HFAMDB_404": "infectious and parasitic diseases",
    "HFAMDB_199": "diabetes mellitus",
    "HFAMDB_377": "external causes",
    "HFAMDB_798": "transport accidents",
    "HFAMDB_771": "suicide",
    "HFAMDB_388": "homicide",
    "HFAMDB_782": "ill-defined causes",
}
YEARS = "1985-2025"


async def main() -> None:
    async with Server() as server:
        for code, label in MEASURES.items():
            base = Path("sdr") / code
            meta = await server.call("get_measure_metadata", {"measure_code": code}, base / "metadata.json")
            offset, rows = 0, 0
            while True:
                answer = await server.call(
                    "get_measure_data",
                    {
                        "measure_code": code,
                        "countries": ["CARINFONET"],
                        "regional_averages": ["WHO_EURO", "CARINFONET"],
                        "years": YEARS,
                        "sex": ["ALL"],
                        "limit": 5000,
                        "offset": offset,
                    },
                    base / f"data_{offset}.json",
                )
                rows += answer["returned"]
                if not answer["has_more"]:
                    break
                offset += answer["returned"]
            server.flush()
            name = (meta.get("measure") or {}).get("short_name") or meta.get("short_name")
            missing = answer["without_data"]
            print(f"{code} ({label}): {rows} rows; name {name!r}; without data {missing}", flush=True)


if __name__ == "__main__":
    asyncio.run(main())
