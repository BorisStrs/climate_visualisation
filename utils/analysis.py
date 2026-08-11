def normalize(series):
    return (series - series.min()) / (series.max() - series.min())

def build_ranking(df):

    df = df.copy()

    # ----------------------------
    # Normalize metrics
    # ----------------------------
    df["total_norm"] = normalize(df["Total (£m)"])
    df["per_capita_norm"] = normalize(df["£ per resident"])
    df["growth_norm"] = normalize(df["growth_pct"])

    # ----------------------------
    # Weighted score
    # ----------------------------
    df["score"] = (
        0.4 * df["total_norm"] +
        0.3 * df["per_capita_norm"] +
        0.3 * df["growth_norm"]
    )

    # ----------------------------
    # Ranking
    # ----------------------------
    df = df.sort_values("score", ascending=False)

    df["rank"] = range(1, len(df) + 1)

    return df