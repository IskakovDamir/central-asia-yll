"""European standard populations for direct age standardisation (ANALYSIS_PLAN.md section 5).

Both are copied from Eurostat, "Revision of the European Standard Population: report of Eurostat's task force",
Methodologies and Working papers KS-RA-13-028, 2013 (https://ec.europa.eu/eurostat/documents/3859598/5926869/
KS-RA-13-028-EN.PDF, SHA-256 of the copy read on 2026-12-08: 01c835b8959f298535e970a609c03faffe1b148687504d3297e805bba819d882):

- ESP 1976: the table "European standard population (Waterhouse et al., 1976)", PDF page 26 (printed page 24).
- ESP 2013: Annex F, "Proposed EU-27 + EFTA standard population", PDF page 122 (printed page 120).

Keys are the first year of each age group; the last key is the open-ended top group.
"""

from __future__ import annotations

from collections.abc import Mapping

ESP_1976: dict[int, int] = {
    0: 1600,
    1: 6400,
    5: 7000,
    10: 7000,
    15: 7000,
    20: 7000,
    25: 7000,
    30: 7000,
    35: 7000,
    40: 7000,
    45: 7000,
    50: 7000,
    55: 6000,
    60: 5000,
    65: 4000,
    70: 3000,
    75: 2000,
    80: 1000,
    85: 1000,
}

ESP_2013: dict[int, int] = {
    0: 1000,
    1: 4000,
    5: 5500,
    10: 5500,
    15: 5500,
    20: 6000,
    25: 6000,
    30: 6500,
    35: 7000,
    40: 7000,
    45: 7000,
    50: 7000,
    55: 6500,
    60: 6000,
    65: 5500,
    70: 5000,
    75: 4000,
    80: 2500,
    85: 1500,
    90: 800,
    95: 200,
}

assert sum(ESP_1976.values()) == 100_000
assert sum(ESP_2013.values()) == 100_000


def weights_for(standard: Mapping[int, int], starts: list[int]) -> dict[int, float]:
    """Collapse a standard onto age groups that start at ``starts`` (sorted; the last group is open-ended).

    Each standard group goes to the data group it falls in. A data group boundary that splits a standard group
    raises an error, so the collapse is exact.
    """
    starts = sorted(starts)
    out = {s: 0.0 for s in starts}
    bounds = sorted(standard)
    for i, lo in enumerate(bounds):
        hi = bounds[i + 1] if i + 1 < len(bounds) else None
        owner = max(s for s in starts if s <= lo)
        inner = [s for s in starts if s > lo and (hi is None or s < hi)]
        if inner:
            raise ValueError(f"Data age group starting at {inner[0]} splits the standard group starting at {lo}.")
        out[owner] += standard[lo]
    return out
