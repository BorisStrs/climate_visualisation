from turtle import st

import plotly.express as px
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import numpy as np
from utils.loader import YEAR_COLS, NORTH_REGIONS, REGIONS
import plotly.graph_objects as go

def apply_style(fig, title=None):

    fig.update_layout(
        title=dict(
            text=title,
            x=0,
            font=dict(size=16, color="black")
        ),

        paper_bgcolor="white",
        plot_bgcolor="white",

        font=dict(
            family="Arial",
            size=12,
            color="black"
        ),

        margin=dict(l=40, r=30, t=60, b=40),

        xaxis=dict(
            showgrid=True,
            gridcolor="rgba(0,0,0,0.08)",
            tickfont=dict(color="black"),
            title=""
        ),

        yaxis=dict(
            showgrid=True,
            gridcolor="rgba(0,0,0,0.08)",
            tickfont=dict(color="black"),
            title=""
        ),

        legend=dict(
            orientation="h",
            y=1.05,
            x=0
        )
    )

    return fig


def plot_growth_bar(df):

    df = df.sort_values("growth_pct", ascending=True)

    fig = px.bar(
        df,
        x="growth_pct",
        y=df.index,
        orientation="h",
        title="Regional Growth % (2025–2050)"
    )

    fig.update_traces(
        texttemplate="%{x:.0f}%",
        textposition="outside",
        marker_color="#2b6ea6"
    )

    fig.update_layout(
        width=1500,
        height=420,
        plot_bgcolor="white",
        paper_bgcolor="white",
        font=dict(color="black"),
        margin=dict(l=80, r=20, t=60, b=40),
        title_x=0.5,
        title=dict(
            text="UK metro regions: Regional Growth % (2025–2050)",
            font=dict(size=15, color="#222222"),
            x=0.05
        )
    )

    fig.update_xaxes(
        gridcolor="rgba(0,0,0,10)",
        title=dict(
            text="",
            font=dict(color="#222222", size=13)
        ),
        tickfont=dict(color="#222222", size=11),   
        

    )
    fig.update_yaxes(
        showgrid=True,
        title=dict(
            text="£ per resident",
            font=dict(color="#222222", size=13)
        ),
        gridcolor="rgba(0,0,0,0.1)",
        tickfont=dict(color="#222222", size=11),   
        
    )

    return fig

def plot_region_trend(df, region, YEAR_COLS):

    row = df.loc[region]

    fig = px.line(
        x=YEAR_COLS,
        y=row[YEAR_COLS],
        markers=True,
        title=f"{region} Trend (2025–2050)"
    )

    fig.update_traces(line=dict(width=3, color="#2b6ea6"))

    fig.update_layout(
        shapes=[
            dict(
                type="rect",
                xref="paper",
                yref="paper",
                x0=0,
                y0=0,
                x1=1,
                y1=1,
                line=dict(color="grey", width=1),
            )
        ],
        width=650,
        height=420,
        plot_bgcolor="white",
        paper_bgcolor="white",
        font=dict(color="black"),
        margin=dict(l=60, r=20, t=60, b=40),
        title_x=0.5
    )

    fig.update_yaxes(
        showgrid=True,
        title=dict(
            text="Co-benefit value (£ Billion)",
            font=dict(color="#222222", size=13)
        ),
        gridcolor="rgba(0,0,0,0.1)",
        tickfont=dict(color="#222222", size=11),   
        
    )
    fig.update_xaxes(
        showgrid=True,
        gridcolor="rgba(0,0,0,0.1)",
        title=dict(
            text="Years",
            font=dict(color="#222222", size=13)
        ),
        tickfont=dict(color="#222222", size=11),   
        

    )

    return fig

def plot_region_annual_change(change_df, region, YEAR_COLS):

    change = change_df.loc[region]

    fig = px.line(
        x=YEAR_COLS,
        y=change,
        markers=True,
        title=f"{region} Annual Change"
    )

    fig.update_traces(line=dict(color="#d4351c"))

    fig.add_hline(
        y=0,
        line_dash="dash",
        line_color="black"
    )

    fig.update_layout(
        shapes=[
            dict(
                type="rect",
                xref="paper",
                yref="paper",
                x0=0,
                y0=0,
                x1=1,
                y1=1,
                line=dict(color="grey", width=1),
            )
        ],
        showlegend=False,
        width=650,
        height=420,
        plot_bgcolor="white",
        paper_bgcolor="white",
        font=dict(color="black"),
        margin=dict(l=60, r=20, t=60, b=40),
        title_x=0.5
    )

    fig.update_xaxes(
        showgrid=True,
        gridcolor="rgba(0,0,0,0.1)",
        title=dict(text="Years", font=dict(color="#222222", size=13)),
        tickfont=dict(color="#222222", size=11)
    )

    fig.update_yaxes(
        gridcolor="rgba(0,0,0,0.1)",
        title=dict(text="Yearly Increase", font=dict(color="#222222", size=13)),
        tickfont=dict(color="#222222", size=11)
    )

    return fig




def plot_all_regions(regional_df):

    fig, ax = plt.subplots(figsize=(13,7))

    for region in regional_df.index:
        ax.plot(
            YEAR_COLS,
            regional_df.loc[region, YEAR_COLS].values,
            linewidth=2,
            label=region
        )

    ax.set_title("All Regional Trends (2025–2050)")
    ax.set_xlabel("Year")
    ax.set_ylabel("Value")

    ax.set_xticks(YEAR_COLS[::5])

    ax.legend(
        bbox_to_anchor=(1.02, 1),
        loc="upper left"
    )

    ax.grid(True, alpha=0.3)

    fig.tight_layout()

    return fig

def all_regions_trend_chart(df, year_cols):
    

    chart_df = df[year_cols].reset_index().rename(columns={"index": "region"})

    chart_df = chart_df.melt(
        id_vars="region",
        var_name="Year",
        value_name="Value"
    )

    fig = px.line(
        chart_df,
        x="Year",
        y="Value",
        color="region",
        markers=True
    )

    # Styling (same system)
    fig.update_layout(
        legend=dict(
        font=dict(color="black", size=12, family="Arial")
        ),
        paper_bgcolor="white",
        plot_bgcolor="#f9f9f9",
        title=dict(
            text="Regional climate co-benefits over time",
            font=dict(size=15, color="#222222"),
            x=0.05
        ),
        xaxis=dict(
            title=dict(text="Year", font=dict(color="#222222", size=13)),
            tickfont=dict(color="#222222", size=11),
            gridcolor="#e0e0e0",
            showline=True,
            linecolor="#cccccc"
        ),
        yaxis=dict(
            title=dict(text="Co-benefit value (£ million)", font=dict(color="#222222", size=13)),
            tickfont=dict(color="#222222", size=11),
            gridcolor="#e0e0e0",
            showline=True,
            linecolor="#cccccc"
        ),
        legend_title="",
        margin=dict(l=60, r=40, t=70, b=60),
        font=dict(family="Arial", size=12, color="#333333")
    )

    return fig

def metro_bar_chart(df):
    fig = px.bar(
        df,
        x="total",
        y="region",
        orientation="h",
        title="Metro Region Totals"
    )
    return fig

def metro_region_cobenefit_chart(df):

    regions = [
        "Greater London",
        "Greater Manchester",
        "West Midlands",
        "West Yorkshire",
        "Liverpool City Region",
        "Tyne & Wear"
    ]

    df = df[df["Region"].isin(regions)].copy()
    df = df.sort_values("Total (£m)", ascending=True)

    df["color"] = df["Region"].apply(
        lambda x: "#d4351c" if x == "Tyne & Wear" else "#2b6ea6"
    )

    fig = px.bar(
        df,
        x="Total (£m)",   # ✅ fixed
        y="Region",
        orientation="h",
        title="Total climate co-benefit value by UK metro region"
    )

    fig.update_traces(
        marker_color=df["color"],
        texttemplate="£%{x:,.0f}m",
        textposition="outside",
        width=0.6
    )

    fig.update_layout(
        shapes=[
            dict(
                type="rect",
                xref="paper",
                yref="paper",
                x0=0, y0=0,
                x1=1, y1=1,
                line=dict(
                    color="rgba(0,0,0,0.1)",  # light grey border
                    width=1
                )
            ),
        ],
        width=1300,
        height=420,
        margin=dict(l=80, r=20, t=60, b=40),
        plot_bgcolor="white",
        paper_bgcolor="white",
        font=dict(color="black"),
        showlegend=False,
        title_x=0.5,
        title=dict(
            text="Regional climate co-benefits cumulative total (2025–2050)",
            font=dict(size=15, color="#222222"),
            x=0.05
        ),
    )
    fig.update_xaxes(
        title=dict(text="Total co-benefit value (£ million)", font=dict(color="black", size=13)),
        tickfont=dict(color="black", size=11),
        showgrid=True,
        gridwidth=1,
        gridcolor="rgba(0,0,0,0.15)",
        zeroline=True,
        zerolinecolor="black",
        zerolinewidth=1
    )
    fig.update_yaxes(
        title=dict(text="Total co-benefit value (£ million)", font=dict(color="black", size=13)),
        tickfont=dict(color="black", size=11),
        showgrid=True,
        gridwidth=1,
        gridcolor="rgba(0,0,0,0.15)",
        zeroline=True,
        zerolinecolor="black",
        zerolinewidth=1
    )

    return fig


def per_capita_chart(df):

    regions = [
        "Greater London",
        "Greater Manchester",
        "West Midlands",
        "West Yorkshire",
        "Liverpool City Region",
        "Tyne & Wear"
    ]
    df = df[df["Region"].isin(regions)].copy()

    df = df[df["Region"].isin(regions)]
    df = df.sort_values("£ per resident", ascending=False)

    df["color"] = df["Region"].apply(
        lambda x: "#d4351c" if x == "Tyne & Wear" else "#1d70b8"
    )

    fig = px.bar(
        df,
        x="Region",
        y="£ per resident",
        title="Co-benefit value per resident",
    )

    # Apply your colors manually
    fig.update_traces(
        marker_color=df["color"],
        texttemplate="£%{y:,.0f}",
        textposition="outside"
    )

    # 🎯 Make it compact & proportional
    fig.update_layout(
        height=450,                     
        width=700,                      
        margin=dict(l=60, r=20, t=60, b=100),  
        title_x=0.5,
        font=dict(color="black", size=12),
        plot_bgcolor="white",
        paper_bgcolor="white",
        xaxis_title=None,
        yaxis_title="£ per resident",
        showlegend=False,
        title=dict(
            text="UK metro regions: Efficiency of Regional climate co-benefits per resident",
            font=dict(size=15, color="#222222"),
            x=0.05
        ),
    )

    
    fig.update_yaxes(
        title=dict(
                text="£ per resident",
                font=dict(color="#222222", size=13)
            ),
        gridcolor="rgba(0,0,0,0.1)",
        tickfont=dict(color="#222222", size=11),   
        range=[0, 2500]

    )

    fig.update_xaxes(
        title=dict(
                text="Regions",
                font=dict(color="#222222", size=13)
            ),
    tickangle=-20,   # clean tilt, not ugly like -45
    tickfont=dict(color="#222222", size=11),
    showgrid=False
)
    return fig



def quadrant_chart(df):
    df = df.copy()

    df["highlight"] = df["Region"].apply(
        lambda x: "Tyne & Wear" if x == "Tyne & Wear" else "Other"
    )

    fig = px.scatter(
        df,
        x="Total (£m)",
        y="£ per resident",
        text="Region",
        color="highlight",
        color_discrete_map={"Tyne & Wear": "#E84C2E", "Other": "#2E5FA3"},
        hover_data={
            "Region": True,
            "Total (£m)": ":,.0f",
            "£ per resident": ":,.0f",
            "Population": ":,.0f"
        },
    )

    x_mean = df["Total (£m)"].mean()
    y_mean = df["£ per resident"].mean()

    fig.add_vline(x=x_mean, line_dash="dash", line_color="#aaaaaa", opacity=0.8)
    fig.add_hline(y=y_mean, line_dash="dash", line_color="#aaaaaa", opacity=0.8)

    fig.update_traces(
    textposition="top center",
    marker=dict(size=14),
    textfont=dict(size=12, color="#222222", family="Arial")
)

# Force text color per trace (px.scatter splits into multiple traces)
    for trace in fig.data:
        trace.textfont = dict(size=12, color="#222222", family="Arial")

    fig.update_layout(
        legend=dict(
        font=dict(color="black", size=12, family="Arial")
        ),
        paper_bgcolor="white",
        plot_bgcolor="#f9f9f9",       # very light grey chart area
        title=dict(
            text="UK metro regions: scale vs efficiency of climate co-benefits",
            font=dict(size=15, color="#222222"),
            x=0.05
        ),
        xaxis=dict(
            title=dict(
                text="Total co-benefit value (£ million)",
                font=dict(color="#222222", size=13)   # ← axis NAME colour
            ),
            tickfont=dict(color="#222222", size=11),           # visible axis labels
            gridcolor="#e0e0e0",       # subtle grid
            zerolinecolor="#cccccc",
            showline=True,
            linecolor="#cccccc",
        ),
        yaxis=dict(
            title=dict(
                text="£ per resident",
                font=dict(color="#222222", size=13)
            ),
            tickfont=dict(color="#222222", size=11),
            gridcolor="#e0e0e0",
            zerolinecolor="#cccccc",
            showline=True,
            linecolor="#cccccc",
        ),
        legend_title="",
        margin=dict(l=60, r=40, t=70, b=60),
        font=dict(family="Arial", size=12, color="#333333")
    )

    return fig

def city_trend_chart(df, region, year_cols):
    legend=dict(
        font=dict(color="black", size=12, family="Arial")
        ),

    values = df.loc[region, year_cols]

    chart_df = pd.DataFrame({
        "Year": year_cols,
        "Value": values.values
    })

    fig = px.line(
        chart_df,
        x="Year",
        y="Value",
        markers=True
    )

    fig.update_traces(
        line=dict(color="#2E5FA3", width=3),
        marker=dict(size=6, color="#2E5FA3")
    )

    fig.update_layout(
        paper_bgcolor="white",
        plot_bgcolor="#f9f9f9",
        title=dict(
            text=f"{region} climate co-benefits over time",
            font=dict(size=15, color="#222222"),
            x=0.05
        ),
        xaxis=dict(
            title=dict(text="Year", font=dict(color="#222222", size=13)),
            tickfont=dict(color="#222222", size=11),
            gridcolor="#e0e0e0",
            showline=True,
            linecolor="#cccccc"
        ),
        yaxis=dict(
            title=dict(text="Co-benefit value (£ million)", font=dict(color="#222222", size=13)),
            tickfont=dict(color="#222222", size=11),
            gridcolor="#e0e0e0",
            showline=True,
            linecolor="#cccccc"
        ),
        margin=dict(l=60, r=40, t=70, b=60),
        font=dict(family="Arial", size=12, color="#333333")
    )

    return fig

def benefits_by_region_chart(df, benefit_cols):

    # reshape data
    chart_df = df[benefit_cols].copy()
    chart_df["REGION"] = df.index

    chart_df = chart_df.melt(
        id_vars="REGION",
        var_name="Benefit",
        value_name="Value"
    )

    fig = px.bar(
        chart_df,
        x="Value",
        y="Regions",
        color="Benefit",
        orientation="h"
    )

    # ---------------------------------------
    # Styling (match your system)
    # ---------------------------------------

    fig.update_layout(
        barmode="stack",

        paper_bgcolor="white",
        plot_bgcolor="#f9f9f9",

        title=dict(
            text="Climate co-benefits by region (composition)",
            font=dict(size=15, color="#222222"),
            x=0.05
        ),

        xaxis=dict(
            title=dict(text="£ million", font=dict(color="#222222", size=13)),
            tickfont=dict(color="#222222", size=11),
            gridcolor="#e0e0e0"
        ),

        yaxis=dict(
            title="",
            tickfont=dict(color="#222222", size=11)
        ),

        legend=dict(
            title="Benefit type",
            x=1.02,
            y=0.5,
            bgcolor="rgba(255,255,255,0.9)"
        ),

        margin=dict(l=80, r=150, t=70, b=60),
        font=dict(family="Arial", size=12, color="#333333")
    )

    return fig



def heatmap(mix: pd.DataFrame) -> go.Figure:
    fig = go.Figure(data=go.Heatmap(
        z=mix.values,
        x=mix.columns.tolist(),
        y=mix.index.tolist(),
        texttemplate="£%{z:,.0f}m",
        colorscale="RdYlGn",
        zmid=0,
        colorbar=dict(
            title=dict(
                text="£ million",
                font=dict(color="black")
            ),
            tickfont=dict(color="black")
        ),
        hovertemplate="<b>%{y}</b><br>%{x}<br>£%{z:,.0f}m<extra></extra>",
    ))

    fig.update_layout(
        title="Benefit Mix Heatmap",
        paper_bgcolor="white",
        plot_bgcolor="white",
        font=dict(family="Arial", size=11, color="black"),
        margin=dict(l=120, r=40, t=70, b=160),

        xaxis=dict(
            tickangle=-40,
            tickfont=dict(size=10, color="black")
        ),

        yaxis=dict(
            tickfont=dict(size=11, color="black"),
            autorange="reversed"
        ),

        height=500,
    )

    return fig


def stacked_bars(mix: pd.DataFrame) -> go.Figure:
    positive = mix.clip(lower=0)
    negative = mix.clip(upper=0)
    regions  = mix.index.tolist()

    colors = px.colors.qualitative.Safe
    fig = go.Figure()

    for i, col in enumerate(mix.columns):
        color = colors[i % len(colors)]

        # Positive bars
        fig.add_trace(go.Bar(
            name=col,
            y=regions,
            x=positive[col].values,
            orientation="h",
            marker_color=color,
            legendgroup=col,
            hovertemplate=f"<b>%{{y}}</b><br>{col}<br>£%{{x:,.0f}}m<extra></extra>",
        ))

        # Negative bars (same color, no duplicate legend)
        fig.add_trace(go.Bar(
            name=col,
            y=regions,
            x=negative[col].values,
            orientation="h",
            marker_color=color,
            legendgroup=col,
            showlegend=False,
            hovertemplate=f"<b>%{{y}}</b><br>{col}<br>£%{{x:,.0f}}m<extra></extra>",
        ))

    fig.add_vline(x=0, line_color="black", line_width=1)

    fig.update_layout(
        barmode="relative",
        title=dict(
            text="Climate co-benefit mix by UK metro region<br><sup>Positive gains vs negative costs</sup>",
            font=dict(size=15, color="#222222"),
            x=0.0
        ),
        paper_bgcolor="white",
        plot_bgcolor="#f9f9f9",
        font=dict(family="Arial", size=12, color="#333333"),
        legend=dict(
            font=dict(color="black"),
            orientation="v",
            x=1.02,
            y=1,
        ),
        xaxis=dict(
            title="£ million (cumulative)",
            tickfont=dict(color="#333333"),
            gridcolor="#e0e0e0",
            zerolinecolor="black",
        ),
        yaxis=dict(
            tickfont=dict(color="#333333"),
            gridcolor="#e0e0e0",
        ),
        margin=dict(l=60, r=200, t=80, b=60),
        height=500,
    )

    return fig

    



LABEL_MAP = {
    "reduced_mortality": "Reduced mortality",
    "sleep_disturbance": "Sleep disturbance",
    "time_saved": "Time saved",
    "amenity": "Amenity",
    "society": "Society",
    "QALY": "Quality-adjusted life years",
    "NHS": "NHS savings"
}

def pathway_bar(df, region):

    d = df[df["region"] == region]

    grouped = (
        d.groupby("damage_pathway")["total"]
        .sum()
        .sort_values(ascending=False)
        .reset_index()
    )
    grouped = grouped[grouped["total"] > 0]

    grouped["damage_pathway"] = grouped["damage_pathway"].replace(LABEL_MAP)

    # convert to %
    grouped["share"] = grouped["total"] / grouped["total"].sum()

    # keep top 6
    grouped = grouped.head(6)

    fig = px.bar(
        grouped,
        x="damage_pathway",
        y="share",
        text=grouped["share"]
    )

    fig.update_traces(
        texttemplate="%{text:.0%}",
        textposition="outside",
        marker_color="#2b6ea6"   # match your other charts
    )

    fig = apply_style(fig, "Main benefit drivers")

    fig.update_layout(yaxis=dict(tickformat=".0%"))

    return fig

def damage_type_bar(df, region):

    d = df[df["region"] == region]

    grouped = (
        d.groupby("damage_type")["total"]
        .sum()
        .sort_values(ascending=False)
        .reset_index()
    )

    grouped["share"] = grouped["total"] / grouped["total"].sum()

    fig = px.bar(
        grouped,
        x="damage_type",
        y="share",
        text=grouped["share"]
    )

    fig.update_traces(
        texttemplate="%{text:.0%}",
        textposition="outside",
        marker_color="#005ea5"
    )

    fig = apply_style(fig, "Impact types")

    fig.update_layout(yaxis=dict(tickformat=".0%"))

    return fig

def pathway_treemap(df, region):

    d = df[df["region"] == region]

    grouped = (
        d.groupby(["co-benefit_type", "damage_pathway"])["total"]
        .sum()
        .reset_index()
    )

    # 🔧 remove zero or negative values (VERY important)
    grouped = grouped[grouped["total"] > 0]

    # 🔧 replace labels
    grouped["damage_pathway"] = grouped["damage_pathway"].replace(LABEL_MAP)

    # 🔧 limit size (too many nodes breaks layout)
    grouped = grouped.sort_values("total", ascending=False).head(20)

    fig = px.treemap(
        grouped,
        path=["co-benefit_type", "damage_pathway"],
        values="total",
        color="total",
        color_continuous_scale="Blues"
    )

    fig.update_layout(
        paper_bgcolor="white",
        plot_bgcolor="white",
        font=dict(color="black"),
        margin=dict(t=50, l=10, r=10, b=10),
        height=450
    )

    return fig

import plotly.express as px

def pathway_100_stacked_bar(df, region):

    # --------------------------------
    # Filter region
    # --------------------------------
    d = df[df["region"] == region].copy()

    # --------------------------------
    # Group data
    # --------------------------------
    grouped = (
        d.groupby(["co-benefit_type", "damage_pathway"])["total"]
        .sum()
        .reset_index()
    )

    # --------------------------------
    # Keep ONLY top pathways (reduce clutter)
    # --------------------------------
    top_pathways = (
        grouped.groupby("damage_pathway")["total"]
        .sum()
        .sort_values(ascending=False)
        .head(5)   # 🔥 change to 4–6 if needed
        .index
    )

    grouped = grouped[grouped["damage_pathway"].isin(top_pathways)]

    # --------------------------------
    # Convert to % share
    # --------------------------------
    grouped["share"] = grouped.groupby("co-benefit_type")["total"] \
        .transform(lambda x: x / x.sum())

    # --------------------------------
    # Clean labels (important)
    # --------------------------------
    grouped["damage_pathway"] = grouped["damage_pathway"].replace(LABEL_MAP)

    # --------------------------------
    # Sort co-benefit types by total
    # --------------------------------
    order = (
        grouped.groupby("co-benefit_type")["total"]
        .sum()
        .sort_values(ascending=False)
        .index
    )

    # --------------------------------
    # Create chart
    # --------------------------------
    fig = px.bar(
        grouped,
        x="co-benefit_type",
        y="share",
        color="damage_pathway",
        text="share"
    )

    # --------------------------------
    # Styling
    # --------------------------------
    fig.update_traces(
        texttemplate="%{text:.0%}",
        textposition="inside",
        marker_line_width=0.5
    )

    fig.update_layout(
        barmode="stack",
        height=600,

        title=dict(
            text=f"{region} — Composition of Co-benefits by Driver",
            font=dict(size=15, color="black"),
            x=0.05
        ),

        xaxis=dict(
            title="Co-benefit type",
            tickfont=dict(color="black"),
            categoryorder="array",
            categoryarray=order
        ),

        yaxis=dict(
            title="Share of total",
            tickformat=".0%",
            tickfont=dict(color="black"),
            gridcolor="#e6e6e6"
        ),

        legend=dict(
            title="Driver",
            orientation="h",
            y=1.15,
            x=0.5,
            xanchor="center",
            font=dict(color="black")
        ),

        plot_bgcolor="white",
        paper_bgcolor="white",
        font=dict(color="black"),

        margin=dict(l=40, r=40, t=80, b=40)
    )

    return fig

def ranking_chart(df):

    df = df.copy()

    # Sort descending (best first)
    df = df.sort_values("score", ascending=False)

# Only reset index if Region is NOT already a column
    if "Region" not in df.columns:
        df = df.reset_index().rename(columns={"index": "Region"})

    # Highlight top region
    colors = [
        "#E84C2E" if i == 0 else "#2b6ea6"
        for i in range(len(df))
    ]

    fig = px.bar(
        df,
        x="Region",
        y="score",
        text="score"
    )

    fig.update_traces(
        marker_color=colors,
        texttemplate="%{text:.2f}",
        textposition="outside",
        textfont=dict(color="black", size=11),
        hovertemplate=(
            "<b>%{x}</b><br>"
            "Score: %{y:.2f}<br>"
            "<extra></extra>"
        )
    )

    fig.update_layout(
        height=450,
        width=750,

        plot_bgcolor="white",
        paper_bgcolor="white",

        title=dict(
            text="Regional Ranking (Composite Score)",
            x=0.05,
            font=dict(size=15, color="black")
        ),

        margin=dict(l=40, r=40, t=60, b=60),

        font=dict(color="black"),

        xaxis=dict(
            title="Region",
            tickangle=-30,
            showgrid=False,
            tickfont=dict(color="black")
        ),

        yaxis=dict(
            title="Composite score",
            gridcolor="#e6e6e6",
            tickfont=dict(color="black")
        ),

        # 🔥 Add border-like effect
        shapes=[
            dict(
                type="rect",
                xref="paper",
                yref="paper",
                x0=0, y0=0, x1=1, y1=1,
                line=dict(color="black", width=1),
                fillcolor="rgba(0,0,0,0)"
            )
        ]
    )

    return fig