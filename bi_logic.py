"""Pure-pandas business logic for the Walmart BI dashboard (no Streamlit imports,
so it can be unit-tested and reused)."""
from __future__ import annotations

from pathlib import Path

import pandas as pd

DATA_PATH = Path(__file__).parent / "data" / "Walmart_Sales.csv"


def load_raw(path: Path = DATA_PATH) -> pd.DataFrame:
    df = pd.read_csv(path)
    df["Date"] = pd.to_datetime(df["Date"], format="%d-%m-%Y")
    df["Store"] = df["Store"].astype(int)
    df["Holiday"] = df["Holiday_Flag"].map({1: "Holiday week", 0: "Regular week"})
    df["Year"] = df["Date"].dt.year
    df["Month"] = df["Date"].dt.month
    df["YearMonth"] = df["Date"].dt.to_period("M").dt.to_timestamp()
    return df.sort_values(["Store", "Date"]).reset_index(drop=True)


def apply_filters(df, stores, date_range, holiday_choice, temp_range):
    start, end = pd.Timestamp(date_range[0]), pd.Timestamp(date_range[1])
    mask = (
        df["Store"].isin(stores)
        & df["Date"].between(start, end)
        & df["Temperature"].between(*temp_range)
    )
    if holiday_choice == "Holiday weeks only":
        mask &= df["Holiday_Flag"] == 1
    elif holiday_choice == "Regular weeks only":
        mask &= df["Holiday_Flag"] == 0
    return df[mask]


def previous_period(df_all, stores, date_range, holiday_choice, temp_range):
    """Same filters, shifted back by the length of the selected window."""
    start, end = pd.Timestamp(date_range[0]), pd.Timestamp(date_range[1])
    span = end - start + pd.Timedelta(days=1)
    prev = (start - span, start - pd.Timedelta(days=1))
    return apply_filters(df_all, stores, prev, holiday_choice, temp_range)


def holiday_uplift(df):
    """% difference between avg weekly sales in holiday vs regular weeks."""
    h = df.loc[df["Holiday_Flag"] == 1, "Weekly_Sales"]
    r = df.loc[df["Holiday_Flag"] == 0, "Weekly_Sales"]
    if h.empty or r.empty:
        return None
    return (h.mean() / r.mean() - 1) * 100


def pct_delta(cur, prev):
    if prev is None or pd.isna(prev) or prev == 0:
        return None
    return (cur / prev - 1) * 100


def store_scorecard(df) -> pd.DataFrame:
    sc = (
        df.groupby("Store")
        .agg(
            Total_Sales=("Weekly_Sales", "sum"),
            Avg_Weekly_Sales=("Weekly_Sales", "mean"),
            Volatility=("Weekly_Sales", lambda s: s.std() / s.mean() * 100 if len(s) > 1 else 0.0),
            Avg_Unemployment=("Unemployment", "mean"),
        )
        .reset_index()
    )
    trend = (
        df.groupby(["Store", "YearMonth"])["Weekly_Sales"].sum()
        .groupby(level=0)
        .apply(lambda s: (s.tail(12) / 1e6).round(3).tolist())
        .rename("Monthly_Trend")
        .reset_index()
    )
    return sc.merge(trend, on="Store").sort_values("Total_Sales", ascending=False)


def build_insight(df):
    """Automated if/elif/else business callouts -> list of (level, message)."""
    out = []
    sc = store_scorecard(df)
    top, bot = sc.iloc[0], sc.iloc[-1]
    share = top["Total_Sales"] / sc["Total_Sales"].sum() * 100
    out.append(("success", f"Top performer: Store {int(top['Store'])} leads with "
                           f"${top['Total_Sales'] / 1e6:,.1f}M ({share:.1f}% of selected sales)."))
    if len(sc) > 1:
        gap = top["Avg_Weekly_Sales"] / bot["Avg_Weekly_Sales"]
        out.append(("info", f"Store {int(bot['Store'])} is the weakest at "
                            f"${bot['Avg_Weekly_Sales'] / 1e3:,.0f}K per week; "
                            f"Store {int(top['Store'])} sells {gap:.1f}x more per week."))
        risky = sc.sort_values("Volatility").iloc[-1]
        if risky["Volatility"] > 20:
            out.append(("warning", f"Action needed: Store {int(risky['Store'])} has highly volatile "
                                   f"sales (CV {risky['Volatility']:.0f}%). Review staffing and inventory planning."))
    up = holiday_uplift(df)
    if up is None:
        out.append(("info", "Holiday uplift is not available for this selection "
                            "(needs both holiday and regular weeks)."))
    elif up > 5:
        out.append(("success", f"Holiday weeks lift average weekly sales by {up:.1f}%. "
                               "Stock up ahead of them."))
    elif up < -5:
        out.append(("warning", f"Holiday weeks are {abs(up):.1f}% BELOW regular weeks in this selection."))
    else:
        out.append(("info", f"Holiday effect is small ({up:+.1f}%) in this selection."))
    if len(df) > 2 and df["Unemployment"].nunique() > 1:
        c = df["Unemployment"].corr(df["Weekly_Sales"])
        if abs(c) >= 0.1:
            out.append(("info", f"Unemployment vs sales correlation is {c:+.2f} in this selection."))
    return out
