"""The broad cause groups of ANALYSIS_PLAN.md section 4.1, written as `who-europe-mcp` queries for each cause list.

A group is a list of (sign, query) terms: its deaths are the sum of the deaths that each query returns, with the
sign applied, age group by age group. "all_other" is all causes minus every other group, so the groups add up to all
causes by construction; `scripts/check_groups.py` checks that no group comes out negative and that the terms of each
list behave as these definitions assume.

ICD-9 years: list 09B reports BTL chapters B01 to B56, which add up to all causes (B00), with detailed items such as
B181 inside their chapter. List 09N (some former USSR countries) reports chapter codes CH01 to CH17 (Table 6 of the
WHO Mortality Database documentation), which add up to all causes, with BTL items such as B27 inside them. Both
properties were checked on 2026-12-08 for every 09N country-year of the five countries.
"""

from __future__ import annotations

Term = tuple[int, str]

GROUP_ORDER = [
    "infectious",
    "neoplasms",
    "diabetes",
    "other_endocrine",
    "ihd",
    "cerebrovascular",
    "other_circulatory",
    "respiratory",
    "digestive",
    "maternal",
    "perinatal",
    "congenital",
    "ill_defined",
    "transport",
    "suicide",
    "homicide",
    "other_external",
    "covid",
    "all_other",
]

LABELS = {
    "infectious": "Infectious and parasitic diseases",
    "neoplasms": "Neoplasms",
    "diabetes": "Diabetes mellitus",
    "other_endocrine": "Other endocrine, nutritional and metabolic diseases",
    "ihd": "Ischaemic heart disease",
    "cerebrovascular": "Cerebrovascular disease",
    "other_circulatory": "Other circulatory diseases",
    "respiratory": "Respiratory diseases",
    "digestive": "Digestive diseases",
    "maternal": "Maternal conditions",
    "perinatal": "Perinatal conditions",
    "congenital": "Congenital anomalies",
    "ill_defined": "Ill-defined causes",
    "transport": "Transport injuries",
    "suicide": "Suicide",
    "homicide": "Homicide",
    "other_external": "Other external causes",
    "covid": "COVID-19",
    "all_other": "All other diseases",
}


def _codes(list_code: str, *codes: str, sign: int = 1) -> list[Term]:
    return [(sign, f"{list_code}:{code}") for code in codes]


ICD10_DETAILED: dict[str, list[Term]] = {
    "infectious": [(1, "A00-B99")],
    "neoplasms": [(1, "C00-D48")],
    "diabetes": [(1, "E10-E14")],
    "other_endocrine": [(1, "E00-E07,E15-E88")],
    "ihd": [(1, "I20-I25")],
    "cerebrovascular": [(1, "I60-I69")],
    "other_circulatory": [(1, "I00-I19,I26-I59,I70-I99")],
    "respiratory": [(1, "J00-J98")],
    "digestive": [(1, "K00-K92")],
    "maternal": [(1, "O00-O99")],
    "perinatal": [(1, "P00-P96")],
    "congenital": [(1, "Q00-Q99")],
    "ill_defined": [(1, "R00-R99")],
    "transport": [(1, "V01-V99")],
    "suicide": [(1, "X60-X84")],
    "homicide": [(1, "X85-Y09")],
    "other_external": [(1, "W00-X59,Y10-Y89")],
}

LIST_101: dict[str, list[Term]] = {
    "infectious": _codes("101", "1001"),
    "neoplasms": _codes("101", "1026"),
    "diabetes": _codes("101", "1052"),
    "other_endocrine": _codes("101", "1051") + _codes("101", "1052", sign=-1),
    "ihd": _codes("101", "1067"),
    "cerebrovascular": _codes("101", "1069"),
    "other_circulatory": _codes("101", "1064") + _codes("101", "1067", "1069", sign=-1),
    "respiratory": _codes("101", "1072"),
    "digestive": _codes("101", "1078"),
    "maternal": _codes("101", "1087"),
    "perinatal": _codes("101", "1092"),
    "congenital": _codes("101", "1093"),
    "ill_defined": _codes("101", "1094"),
    "transport": _codes("101", "1096"),
    "suicide": _codes("101", "1101"),
    "homicide": _codes("101", "1102"),
    "other_external": _codes("101", "1095") + _codes("101", "1096", "1101", "1102", sign=-1),
    "covid": _codes("101", "1903"),
}

LIST_09B: dict[str, list[Term]] = {
    "infectious": _codes("09B", "B01", "B02", "B03", "B04", "B05", "B06", "B07"),
    "neoplasms": _codes("09B", "B08", "B09", "B10", "B11", "B12", "B13", "B14", "B15", "B16", "B17"),
    "diabetes": _codes("09B", "B181"),
    "other_endocrine": _codes("09B", "B18", "B19") + _codes("09B", "B181", sign=-1),
    "ihd": _codes("09B", "B27"),
    "cerebrovascular": _codes("09B", "B29"),
    "other_circulatory": _codes("09B", "B25", "B26", "B28", "B30"),
    "respiratory": _codes("09B", "B31", "B32"),
    "digestive": _codes("09B", "B33", "B34"),
    "maternal": _codes("09B", "B38", "B39", "B40", "B41"),
    "perinatal": _codes("09B", "B45"),
    "congenital": _codes("09B", "B44"),
    "ill_defined": _codes("09B", "B46"),
    "transport": _codes("09B", "B47"),
    "suicide": _codes("09B", "B54"),
    "homicide": _codes("09B", "B55"),
    "other_external": _codes("09B", "B48", "B49", "B50", "B51", "B52", "B53", "B56"),
}

LIST_09N: dict[str, list[Term]] = {
    "infectious": _codes("09N", "CH01"),
    "neoplasms": _codes("09N", "CH02"),
    "diabetes": _codes("09N", "B181"),
    "other_endocrine": _codes("09N", "CH03") + _codes("09N", "B181", sign=-1),
    "ihd": _codes("09N", "B27"),
    "cerebrovascular": _codes("09N", "B29"),
    "other_circulatory": _codes("09N", "CH07") + _codes("09N", "B27", "B29", sign=-1),
    "respiratory": _codes("09N", "CH08"),
    "digestive": _codes("09N", "CH09"),
    "maternal": _codes("09N", "CH11"),
    "perinatal": _codes("09N", "CH15"),
    "congenital": _codes("09N", "CH14"),
    "ill_defined": _codes("09N", "CH16"),
    "transport": _codes("09N", "B47"),
    "suicide": _codes("09N", "B54"),
    "homicide": _codes("09N", "B55"),
    "other_external": _codes("09N", "CH17") + _codes("09N", "B47", "B54", "B55", sign=-1),
}


def definitions(icd_list: str) -> dict[str, list[Term]]:
    """Return the group terms for a cause list, without "all_other" (computed as the remainder)."""
    if icd_list == "104":
        return {**ICD10_DETAILED, "covid": [(1, "U07.1-U07.2")]}
    if icd_list == "103":
        # Three-character data cannot separate U07.0 (vaping-related disorder) from COVID-19 (U07.1, U07.2).
        return {**ICD10_DETAILED, "covid": [(1, "U07")]}
    if icd_list == "101":
        return dict(LIST_101)
    if icd_list in ("09B", "09A"):
        return dict(LIST_09B)
    if icd_list == "09N":
        return dict(LIST_09N)
    raise ValueError(f"No cause group definitions for list {icd_list!r}.")


def queries(icd_list: str) -> list[str]:
    """Every distinct query a list needs, plus "all"."""
    seen = ["all"]
    for terms in definitions(icd_list).values():
        for _sign, query in terms:
            if query not in seen:
                seen.append(query)
    return seen
