import pandas as pd
import streamlit as st

YEAR_COLS = [str(y) for y in range(2025, 2051)]

# =====================================================
# CO-BENEFIT COLUMNS
# =====================================================


CO_BENEFIT_COLS = [
    'air_quality',
    'congestion',
    'dampness',
    'diet_change',
    'excess_cold',
    'excess_heat',
    'hassle_costs',
    'noise',
    'physical_activity',
    'road_repairs',
    'road_safety'
]

# =====================================================
# REGION DEFINITIONS
# =====================================================

REGIONS = {
    "Greater London": [
        'City of London', 'Barking and Dagenham', 'Barnet', 'Bexley',
        'Brent', 'Bromley', 'Camden', 'Croydon', 'Ealing', 'Enfield',
        'Greenwich', 'Hackney', 'Hammersmith and Fulham', 'Haringey',
        'Harrow', 'Havering', 'Hillingdon', 'Hounslow', 'Islington',
        'Kensington and Chelsea', 'Kingston upon Thames', 'Lambeth',
        'Lewisham', 'Merton', 'Newham', 'Redbridge',
        'Richmond upon Thames', 'Southwark', 'Sutton',
        'Tower Hamlets', 'Waltham Forest', 'Wandsworth',
        'Westminster'
    ],

    "Greater Manchester": [
        'Manchester', 'Bolton', 'Bury', 'Oldham', 'Rochdale',
        'Salford', 'Stockport', 'Tameside', 'Trafford', 'Wigan'
    ],

    "West Midlands": [
        'Birmingham', 'Coventry', 'Dudley', 'Sandwell',
        'Solihull', 'Walsall', 'Wolverhampton'
    ],

    "West Yorkshire": [
        'Leeds', 'Bradford', 'Calderdale',
        'Kirklees', 'Wakefield'
    ],

    "Liverpool City Region": [
        'Liverpool', 'Knowsley', 'Sefton',
        'Wirral', 'St. Helens', 'Halton'
    ],

    "Tyne & Wear": [
        'Newcastle upon Tyne', 'Gateshead',
        'Sunderland', 'North Tyneside',
        'South Tyneside'
    ]
}
NORTH_REGIONS = [
    "Greater Manchester",
    "West Yorkshire",
    "Liverpool City Region",
    "Tyne & Wear",
]

# =====================================================
# HELPERS
# =====================================================
@st.cache_data
def map_region(local_authority):
    for region, members in REGIONS.items():
        if local_authority in members:
            return region
    return "Other"

# =====================================================
# MAIN LOADERS 
# =====================================================

@st.cache_data
def load_lookups():
    return pd.read_csv('Co-benefits/lookups/lookups.csv', sep=';').drop(columns=['Unnamed: 4'], errors='ignore')    

import pandas as pd

@st.cache_data
def load_level1():

    # ----------------------------
    # Load files
    # ----------------------------

    lookup = pd.read_csv(
        "Co-benefits/lookups/lookups.csv",
        sep=";"
    ).drop(columns=["Unnamed: 4"], errors="ignore")

    level1 = pd.read_csv(
        "Co-benefits/data/level_1/level_1.csv",
        sep=";",
        decimal=","
    )

    # ----------------------------
    # Ensure numeric
    # ----------------------------

    level1[CO_BENEFIT_COLS] = level1[CO_BENEFIT_COLS].apply(
        pd.to_numeric,
        errors="coerce"
    )

    # ----------------------------
    # Merge lookup
    # ----------------------------

    df = level1.merge(
        lookup[["small_area", "local_authority"]],
        on="small_area",
        how="left"
    )

    # ----------------------------
    # Map region
    # ----------------------------

    df["region"] = df["local_authority"].apply(map_region)

    # ----------------------------
    # Total per row
    # ----------------------------

    df["total"] = df[CO_BENEFIT_COLS].sum(axis=1)

    return df

@st.cache_data
def load_level2():
    df = pd.read_csv('Co-benefits/data/level_2/level_2.csv', sep=';', dtype={
        'small_area': 'category', 'co-benefit_type': 'category'
    })
    df = df[df['co-benefit_type'] != 'sum']
    year_cols = [str(y) for y in range(2025, 2051)]
    df[year_cols] = df[year_cols].apply(
        lambda s: pd.to_numeric(
            s.astype(str).str.replace(",", "", regex=False),
            errors="coerce"
        )
    )
    return df

# =====================================================
# REGION SUMMARY
# =====================================================
@st.cache_data
def load_regional_df() -> pd.DataFrame:
    lookup = pd.read_csv('Co-benefits/lookups/lookups.csv', sep=';').drop(columns=['Unnamed: 4'], errors='ignore')

    level2 = pd.read_csv(
        'Co-benefits/data/level_2/level_2.csv',
        sep=';',
        dtype={'small_area': 'category', 'co-benefit_type': 'category'}
    )

    level2 = level2[level2['co-benefit_type'] != 'sum']

    level2[YEAR_COLS] = level2[YEAR_COLS].apply(
        lambda s: pd.to_numeric(
            s.astype(str).str.replace(",", "", regex=False),
            errors='coerce'
        )
    )

    df = level2.merge(lookup[['small_area', 'local_authority']], on='small_area')
    annual = df.groupby('local_authority')[YEAR_COLS].sum()

    regional_data = {
        region: annual.loc[[la for la in las if la in annual.index]].sum()
        for region, las in REGIONS.items()
    }

    regional_df = pd.DataFrame(regional_data).T
    regional_df.columns = YEAR_COLS

    # Growth metrics
    regional_df["growth_abs"] = regional_df["2050"] - regional_df["2025"]
    regional_df["growth_pct"] = (regional_df["growth_abs"] / regional_df["2025"]) * 100

    
    regional_change_df = regional_df[YEAR_COLS].diff(axis=1).fillna(0)

    return regional_df, regional_change_df

@st.cache_data
def load_metro_totals():

    lookup = pd.read_csv(
        "Co-benefits/lookups/lookups.csv",
        sep=";"
    ).drop(columns=["Unnamed: 4"], errors="ignore")

    level1 = pd.read_csv(
        "Co-benefits/data/level_1/level_1.csv",
        sep=";",
        decimal=","
    )

    level1[CO_BENEFIT_COLS] = level1[CO_BENEFIT_COLS].apply(
        pd.to_numeric,
        errors="coerce"
    )

    df = level1.merge(
        lookup[["small_area", "local_authority"]],
        on="small_area",
        how="left"
    )

    by_la = df.groupby("local_authority")[CO_BENEFIT_COLS].sum()
    by_la["total"] = by_la.sum(axis=1)

    rows = []

    for region, members in REGIONS.items():
        subset = by_la.loc[by_la.index.isin(members)]
        total = subset["total"].sum()

        rows.append([region, total])

    region_df = pd.DataFrame(
        rows,
        columns=["Region", "Total"]
    ).sort_values("Total", ascending=True)

    return region_df


@st.cache_data
def load_per_capita_totals():

    lookup = pd.read_csv(
        "Co-benefits/lookups/lookups.csv",
        sep=";"
    ).drop(columns=["Unnamed: 4"], errors="ignore")

    level1 = pd.read_csv(
        "Co-benefits/data/level_1/level_1.csv",
        sep=";",
        decimal=","
    )

    # Convert numeric
    level1[CO_BENEFIT_COLS] = level1[CO_BENEFIT_COLS].apply(
        pd.to_numeric,
        errors="coerce"
    )

    # Merge lookup (NOW includes population)
    df = level1.merge(
        lookup[["small_area", "local_authority", "population"]],
        on="small_area",
        how="left"
    )

    # Aggregate co-benefits by local authority
    by_la = df.groupby("local_authority")[CO_BENEFIT_COLS].sum()
    by_la["total"] = by_la.sum(axis=1)

    # Aggregate population by local authority
    pop_by_la = df.groupby("local_authority")["population"].sum()

    rows = []

    for region, members in REGIONS.items():

        subset = by_la.loc[by_la.index.isin(members)]

        total = subset["total"].sum()

        # 🔑 NEW: get population from lookup
        region_population = pop_by_la.loc[
            pop_by_la.index.isin(members)
        ].sum()

        per_capita = total * 1_000_000 / region_population

        rows.append([
            region,
            total,
            region_population,
            per_capita
        ])

    result = pd.DataFrame(
        rows,
        columns=[
            "Region",
            "Total (£m)",
            "Population",
            "£ per resident"
        ]
    )

    return result

def load_city_data() -> pd.DataFrame:
    lookup = pd.read_csv("Co-benefits/lookups/lookups.csv", sep=';').drop(columns=['Unnamed: 4'], errors='ignore')

    level2 = pd.read_csv(
        "data/level_2/level_2.csv",
        sep=';',
        dtype={"small_area": "category", "co-benefit_type": "category"}
    )

    level2 = level2[level2["co-benefit_type"] != "sum"]

    level2[YEAR_COLS] = level2[YEAR_COLS].replace(
        ['#DIV/0!', '#VALUE!', '#N/A', 'inf', '-inf'], pd.NA
    )

    for col in YEAR_COLS:
        level2[col] = pd.to_numeric(
            level2[col].astype(str).str.replace(',', '', regex=False),
            errors='coerce'
        )

    df = level2.merge(lookup[['small_area', 'local_authority']], on='small_area')
    df["total_2025_2050"] = df[YEAR_COLS].sum(axis=1)

    return df


def get_region_summary(df: pd.DataFrame, las: list) -> pd.Series:
    city = df[df["local_authority"].isin(las)]
    summary = city.groupby("co-benefit_type")["total_2025_2050"].sum()
    return summary.sort_values(ascending=False)


print(load_lookups().head())


@st.cache_data
def build_mix_table(by_la):
    rows = []
    for region, members in REGIONS.items():
        subset = by_la[by_la["local_authority"].isin(members)]  # ← filter by column, not index
        totals = subset[CO_BENEFIT_COLS].sum()                  # ← sum only benefit cols
        totals["Region"] = region
        rows.append(totals)

    mix = pd.DataFrame(rows).set_index("Region")
    mix = mix[CO_BENEFIT_COLS]
    mix = mix.apply(pd.to_numeric, errors='coerce').fillna(0)

    return mix

@st.cache_data(ttl=3600)
def load_level3():

    lookup = load_lookups()

    YEAR_COLS = [str(y) for y in range(2025, 2051)]

    usecols = [
        "small_area",
        "co-benefit_type",
        "damage_pathway",
        "damage_type",
    ] + YEAR_COLS

    df = pd.read_csv(
        "Co-benefits/data/level_3/level_3.csv",
        sep=";",
        usecols=usecols,
        dtype={
            "small_area": "category",
            "co-benefit_type": "category",
            "damage_pathway": "category",
            "damage_type": "category"
        }
    )

    # ✅ FIXED DECIMAL HANDLING
    df[YEAR_COLS] = df[YEAR_COLS].apply(
        lambda s: pd.to_numeric(
            s.astype(str).str.replace(",", ".", regex=False),
            errors="coerce"
        )
    )

    df = df.merge(
        lookup[["small_area", "local_authority"]],
        on="small_area"
    )

    region_map = {
        la: region
        for region, las in REGIONS.items()
        for la in las
    }

    df["region"] = df["local_authority"].map(region_map).fillna("Other")

    import numpy as np
    df["total"] = np.nansum(df[YEAR_COLS].values, axis=1)

    df = df.groupby(
        ["region", "co-benefit_type", "damage_pathway", "damage_type"],
        observed=True
    )["total"].sum().reset_index()

    return df

