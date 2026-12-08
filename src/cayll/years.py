"""Countries, years with data and the windows of ANALYSIS_PLAN.md section 3."""

COUNTRIES = {
    "KAZ": "Kazakhstan",
    "KGZ": "Kyrgyzstan",
    "TJK": "Tajikistan",
    "TKM": "Turkmenistan",
    "UZB": "Uzbekistan",
}

# National-level years in the WHO Mortality Database from 1991 on (WHO availability file of 20 February 2026).
YEARS = {
    "KAZ": list(range(1991, 2025)),
    "KGZ": list(range(1991, 2024)),
    "TJK": list(range(1991, 2006)) + list(range(2016, 2023)),
    "TKM": list(range(1991, 2016)),
    "UZB": list(range(1991, 2006)) + list(range(2009, 2025)),
}

WINDOWS = {
    "early": {c: list(range(1991, 1996)) for c in COUNTRIES},
    "latest": {
        "KAZ": list(range(2020, 2025)),
        "KGZ": list(range(2019, 2024)),
        "TJK": list(range(2018, 2023)),
        "TKM": list(range(2011, 2016)),
        "UZB": list(range(2020, 2025)),
    },
    "pre_pandemic": {
        "KAZ": list(range(2015, 2020)),
        "KGZ": list(range(2015, 2020)),
        "TJK": list(range(2016, 2020)),
        "UZB": list(range(2015, 2020)),
    },
}

SEXES = ["MALE", "FEMALE", "ALL"]
