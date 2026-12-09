"""Walmart Executive BI Dashboard"""
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import streamlit as st
from plotly.subplots import make_subplots
import bi_logic as bl

st.set_page_config(
    page_title="Walmart Executive BI Dashboard",
    page_icon="🛒",
    layout="wide"
)

# Walmart brand color palette
NAVY = "#041E42"
WALMART_BLUE = "#0071CE"
YELLOW = "#FFC220"
CYAN = "#00A8E0"
GREEN = "#78BE20"
LIGHT_BLUE = "#E6F1FA"
WHITE = "#FFFFFF"
PALETTE = [WALMART_BLUE, YELLOW, CYAN, GREEN, NAVY]
px.defaults.color_discrete_sequence = PALETTE


# Custom Walmart styling
st.markdown("""
<style>
    /* =================================
1. Main Dashboard
    ================================= */
    .stApp {
        background-color: #FFFFFF;
        color: #041E42;
    }

    h2, h3 {
        color: #041E42;
    }

    /* =================================
2. Sidebar
    ================================= */
    [data-testid="stSidebar"] {
        background-color: #041E42;
    }

    [data-testid="stSidebar"] h1,
    [data-testid="stSidebar"] h2,
    [data-testid="stSidebar"] h3,
    [data-testid="stSidebar"] label,
    [data-testid="stSidebar"] .stMarkdown p {
        color: #FFFFFF !important;
    }

    /* =================================
    3. Date Range Picker
    ================================= */
    [data-testid="stSidebar"] [data-testid="stDateInput"] label {
        color: #FFFFFF !important;
    }

    [data-testid="stSidebar"] [data-testid="stDateInput"] input {
        background-color: #FFFFFF !important;
        color: #041E42 !important;
        -webkit-text-fill-color: #041E42 !important;
        caret-color: #0071CE !important;
    }

    [data-testid="stSidebar"] [data-testid="stDateInput"] [data-baseweb="input"] {
        background-color: #FFFFFF !important;
        border: 1px solid #0071CE !important;
        border-radius: 8px !important;
    }

    [data-testid="stSidebar"] [data-testid="stDateInput"] svg {
        color: #0071CE !important;
    }

    [data-testid="stDateInput"] input::selection {
        background-color: #FFC220 !important;
        color: #041E42 !important;
        -webkit-text-fill-color: #041E42 !important;
    }

    /* Calendar popup */
    [data-baseweb="calendar"] {
        background-color: #FFFFFF !important;
        color: #041E42 !important;
    }

    [data-baseweb="calendar"] button {
        color: #041E42 !important;
    }

    [data-baseweb="calendar"] [aria-selected="true"] {
        background-color: #0071CE !important;
        color: #FFFFFF !important;
    }

    /* =================================
    4. Multiselect - Selected Stores
    ================================= */
    [data-testid="stSidebar"] [data-baseweb="tag"] {
        background-color: #0071CE !important;
        border: 1px solid #FFC220 !important;
        border-radius: 6px !important;
    }

    [data-testid="stSidebar"] [data-baseweb="tag"] span {
        color: #FFFFFF !important;
    }

    [data-testid="stSidebar"] [data-baseweb="tag"] svg {
        fill: #FFFFFF !important;
        color: #FFFFFF !important;
    }

    [data-testid="stSidebar"] [data-baseweb="select"] {
        background-color: #FFFFFF !important;
        border-radius: 8px !important;
    }

    [data-testid="stSidebar"] [data-baseweb="select"] input {
        color: #041E42 !important;
        -webkit-text-fill-color: #041E42 !important;
    }

    [data-testid="stSidebar"] [data-baseweb="tag"],
    [data-testid="stSidebar"] span[data-baseweb="tag"] {
        background: #0071CE !important;
        background-color: #0071CE !important;
        border: 1px solid #FFC220 !important;
        color: #FFFFFF !important;
    }

    [data-testid="stSidebar"] [data-baseweb="tag"] *,
    [data-testid="stSidebar"] [data-baseweb="tag"] span,
    [data-testid="stSidebar"] [data-baseweb="tag"] svg {
        color: #FFFFFF !important;
        fill: #FFFFFF !important;
    }
    
    /* =================================
    5. Radio Buttons - Week Type
    ================================= */
    [data-testid="stSidebar"] [data-testid="stRadio"] label {
        color: #FFFFFF !important;
    }

    [data-testid="stSidebar"] [data-baseweb="radio"]:has(input:checked) > span:first-child,
    [data-testid="stSidebar"] [data-baseweb="radio"]:has(input:checked) > div:first-child:not(:only-child) {
        background: radial-gradient(
            circle,
            #FFFFFF 0 38%,
            transparent 42%
        ) !important;
        border: 2px solid #FFFFFF !important;
    }

    [data-testid="stSidebar"] [data-baseweb="radio"] > span:first-child::before,
    [data-testid="stSidebar"] [data-baseweb="radio"] > span:first-child::after,
    [data-testid="stSidebar"] [data-baseweb="radio"] > span:first-child > * {
        display: none !important;
    }

    [data-testid="stSidebar"] [role="radio"] {
        border-color: #FFFFFF !important;
    }

    /* =================================
    6. Temperature Slider - White
    ================================= */

    /* Labels, min/max ticks, thumb values */
    [data-testid="stSidebar"] [data-testid="stSlider"] label,
    [data-testid="stSidebar"] [data-testid="stSlider"] label *,
    [data-testid="stSidebar"] [data-testid="stSlider"] [data-testid="stSliderThumbValue"],
    [data-testid="stSidebar"] [data-testid="stSlider"] [data-testid="stSliderThumbValue"] *,
    [data-testid="stSidebar"] [data-testid="stSlider"] [data-testid="stThumbValue"],
    [data-testid="stSidebar"] [data-testid="stSlider"] [data-testid="stSliderTickBarMin"],
    [data-testid="stSidebar"] [data-testid="stSlider"] [data-testid="stSliderTickBarMax"],
    [data-testid="stSidebar"] [data-testid="stSlider"] [data-testid="stTickBarMin"],
    [data-testid="stSidebar"] [data-testid="stSlider"] [data-testid="stTickBarMax"] {
        color: #FFFFFF !important;
        opacity: 1 !important;
    }

    /* The line (track): Root > Track > InnerTrack */
    [data-testid="stSidebar"] [data-testid="stSlider"] [data-baseweb="slider"] > div:first-child > div,
    [data-testid="stSidebar"] [data-testid="stSlider"] [data-baseweb="slider"] div[style*="gradient"] {
        background: #FFFFFF !important;
        background-image: none !important;
        height: 6px !important;
        border-radius: 3px !important;
    }

    /* Thumbs */
    [data-testid="stSidebar"] [data-testid="stSlider"] [data-baseweb="slider"] [role="slider"] {
        background-color: #FFFFFF !important;
        border: 2px solid #0071CE !important;
        box-shadow: 0 0 0 3px rgba(255, 255, 255, 0.45) !important;
    }

    /* =================================
    7. Dashboard Header
    ================================= */
    .banner {
        background: linear-gradient(
            110deg,
            #041E42,
            #0071CE,
            #00A8E0
        );
        padding: 1.2rem 1.5rem;
        border-radius: 16px;
        margin-bottom: 1rem;
        border-bottom: 5px solid #FFC220;
    }

    .banner h1,
    .banner p {
        color: #FFFFFF;
        margin: 0;
    }

    .banner p {
        margin-top: 0.3rem;
    }

    /* =================================
    8. KPI Cards
    ================================= */
    div[data-testid="stMetric"] {
        background-color: #FFFFFF;
        border-radius: 14px;
        padding: 14px 16px;
        border: 1px solid #DCE5EF;
        border-left: 6px solid #0071CE;
        box-shadow: 0 3px 10px rgba(4, 30, 66, 0.08);
    }

    [data-testid="stHorizontalBlock"] [data-testid="column"]:nth-child(1)
    div[data-testid="stMetric"] {
        border-left-color: #0071CE;
    }

    [data-testid="stHorizontalBlock"] [data-testid="column"]:nth-child(2)
    div[data-testid="stMetric"] {
        border-left-color: #FFC220;
    }

    [data-testid="stHorizontalBlock"] [data-testid="column"]:nth-child(3)
    div[data-testid="stMetric"] {
        border-left-color: #00A8E0;
    }

    [data-testid="stHorizontalBlock"] [data-testid="column"]:nth-child(4)
    div[data-testid="stMetric"] {
        border-left-color: #78BE20;
    }

    [data-testid="stHorizontalBlock"] [data-testid="column"]:nth-child(5)
    div[data-testid="stMetric"] {
        border-left-color: #041E42;
    }

    /* =================================
    9. Download Button
    ================================= */
    .stDownloadButton button {
        background-color: #0071CE;
        color: #FFFFFF;
        border: 2px solid #FFC220;
        border-radius: 8px;
        font-weight: 600;
    }

    .stDownloadButton button:hover {
        background-color: #041E42;
        color: #FFFFFF;
        border-color: #FFC220;
    }

    /* =================================
    10. Data Table
    ================================= */
    [data-testid="stDataFrame"] {
        border: 1px solid #DCE5EF;
        border-radius: 10px;
    }

</style>
""", unsafe_allow_html=True)


# Load and cache data
@st.cache_data
def load_data() -> pd.DataFrame:
    return bl.load_raw()

df = load_data()

# Dashboard header
st.markdown(
    '<div class="banner"><h1>🛒 Walmart Executive BI Dashboard</h1>'
    '<p>45 stores, weekly sales, Feb 2010 to Oct 2012. '
    'Source: Walmart Sales dataset (Kaggle).</p></div>',
    unsafe_allow_html=True
)

# Sidebar filters
st.sidebar.header("Filters (OLAP slice & dice)")

all_stores = sorted(df["Store"].unique().tolist())
stores = st.sidebar.multiselect(
    "Store",
    all_stores,
    default=all_stores
)

dmin = df["Date"].min().date()
dmax = df["Date"].max().date()
date_range = st.sidebar.date_input(
    "Date range",
    value=(dmin, dmax),
    min_value=dmin,
    max_value=dmax,
    format="DD/MM/YYYY"
)

holiday_choice = st.sidebar.radio(
    "Week type",
    ["All weeks", "Holiday weeks only", "Regular weeks only"]
)

tmin = float(df["Temperature"].min())
tmax = float(df["Temperature"].max())
temp_range = st.sidebar.slider(
    "Temperature (°F)",
    tmin,
    tmax,
    (tmin, tmax),
    key="temp_slider"
)

# Handle empty or incomplete filters
if not stores:
    st.warning("Select at least one store in the sidebar.")
    st.stop()

if not isinstance(date_range, (tuple, list)) or len(date_range) != 2:
    st.warning("Pick both a start and an end date.")
    st.stop()

filtered = bl.apply_filters(
    df, stores, date_range, holiday_choice, temp_range
)

if filtered.empty:
    st.warning(
        "No data matches these filters. Widen the date range, "
        "temperature range or week type."
    )
    st.stop()

prev = bl.previous_period(
    df, stores, date_range, holiday_choice, temp_range
)

# KPI calculations
total = filtered["Weekly_Sales"].sum()
avg_week = filtered["Weekly_Sales"].mean()

d_total = (
    bl.pct_delta(total, prev["Weekly_Sales"].sum())
    if not prev.empty else None
)
d_avg = (
    bl.pct_delta(avg_week, prev["Weekly_Sales"].mean())
    if not prev.empty else None
)

uplift = bl.holiday_uplift(filtered)
sc = bl.store_scorecard(filtered)
top = sc.iloc[0]

fmt = lambda v: None if v is None else f"{v:+.1f}% vs prior period"

# KPI cards
k1, k2, k3, k4, k5 = st.columns(5)

k1.metric("Total Sales", f"${total / 1e6:,.1f}M", fmt(d_total))
k2.metric("Avg Weekly Sales / Store", f"${avg_week / 1e3:,.0f}K", fmt(d_avg))
k3.metric(
    "Holiday Uplift",
    "n/a" if uplift is None else f"{uplift:+.1f}%",
    None if uplift is None else "vs regular weeks",
    delta_color="off"
)
k4.metric(
    "Top Store",
    f"Store {int(top['Store'])}",
    f"${top['Total_Sales'] / 1e6:,.1f}M total",
    delta_color="off"
)

avg_unemployment = filtered["Unemployment"].mean()
k5.metric(
    "Avg Unemployment",
    f"{avg_unemployment:.2f}%",
    "Target < 8.0%" if avg_unemployment < 8 else "Above 8.0% target",
    delta_color="normal" if avg_unemployment < 8 else "inverse"
)

if prev.empty:
    st.caption(
        "No earlier data exists for the prior-period comparison "
        "with this window, so deltas are hidden."
    )

# Automated insights
st.subheader("💡 Automated Insights")

for level, msg in bl.build_insight(filtered):
    {"success": st.success, "warning": st.warning, "info": st.info}[level](msg)

st.divider()

# Chart 1: Sales trend over time
st.subheader("1. Sales Trend Over Time")

weekly = filtered.groupby("Date", as_index=False).agg(
    Sales=("Weekly_Sales", "sum"),
    Holiday=("Holiday_Flag", "max")
)
weekly["MA4"] = weekly["Sales"].rolling(4, min_periods=1).mean()

fig1 = make_subplots(specs=[[{"secondary_y": True}]])

fig1.add_trace(
    go.Scatter(
        x=weekly["Date"],
        y=weekly["Sales"],
        name="Weekly sales",
        mode="lines",
        line=dict(color=WALMART_BLUE, width=2.5)
    ),
    secondary_y=False
)

fig1.add_trace(
    go.Scatter(
        x=weekly["Date"],
        y=weekly["MA4"],
        name="4-week moving avg",
        mode="lines",
        line=dict(color=YELLOW, width=3.5, dash="dot")
    ),
    secondary_y=False
)

hol = weekly[weekly["Holiday"] == 1]

fig1.add_trace(
    go.Scatter(
        x=hol["Date"],
        y=hol["Sales"],
        name="Holiday week",
        mode="markers",
        marker=dict(
            color=CYAN,
            size=13,
            symbol="diamond",
            line=dict(color=WHITE, width=1.5)
        )
    ),
    secondary_y=False
)

unemployment = filtered.groupby("Date")["Unemployment"].mean()

fig1.add_trace(
    go.Scatter(
        x=unemployment.index,
        y=unemployment.values,
        name="Avg unemployment %",
        mode="lines",
        line=dict(color=GREEN, width=2.5)
    ),
    secondary_y=True
)

fig1.update_layout(
    hovermode="x unified",
    template="plotly_white",
    height=430,
    legend=dict(orientation="h", y=1.12)
)
fig1.update_yaxes(title_text="Sales ($)", secondary_y=False)
fig1.update_yaxes(title_text="Unemployment %", secondary_y=True)

st.plotly_chart(fig1, use_container_width=True)

# Charts 2 and 3
c1, c2 = st.columns(2)

# Chart 2: Store ranking
with c1:
    st.subheader("2. Store Ranking (Top 15)")

    rank = sc.head(15).sort_values("Total_Sales")
    rank["Store_Label"] = "Store " + rank["Store"].astype(str)

    fig2 = px.bar(
        rank,
        x="Total_Sales",
        y="Store_Label",
        orientation="h",
        color="Volatility",
        color_continuous_scale=[
            [0, LIGHT_BLUE],
            [0.5, WALMART_BLUE],
            [1, NAVY]
        ],
        text_auto=".3s",
        labels={
            "Total_Sales": "Total sales ($)",
            "Store_Label": "",
            "Volatility": "Volatility (CV %)"
        },
        template="plotly_white"
    )

    fig2.update_layout(height=450)
    st.plotly_chart(fig2, use_container_width=True)
    st.caption(
        "Bar length = total sales; colour = sales volatility "
        "(coefficient of variation)."
    )

# Chart 3: Economic drivers
with c2:
    st.subheader("3. Economic Drivers vs Sales")

    driver = st.selectbox(
        "Driver",
        ["Unemployment", "CPI", "Temperature", "Fuel_Price"]
    )

    pts = filtered.groupby("Store", as_index=False).agg(
        Weekly_Sales=("Weekly_Sales", "mean"),
        Driver=(driver, "mean"),
        Total=("Weekly_Sales", "sum")
    )
    pts["Store_Label"] = "Store " + pts["Store"].astype(str)

    try:
        fig3 = px.scatter(
            pts,
            x="Driver",
            y="Weekly_Sales",
            size="Total",
            hover_name="Store_Label",
            color_discrete_sequence=[WALMART_BLUE],
            trendline="ols" if len(pts) > 2 else None,
            labels={
                "Driver": driver,
                "Weekly_Sales": "Avg weekly sales ($)"
            },
            template="plotly_white"
        )
    except Exception:
        fig3 = px.scatter(
            pts,
            x="Driver",
            y="Weekly_Sales",
            size="Total",
            hover_name="Store_Label",
            color_discrete_sequence=[NAVY],
            labels={
                "Driver": driver,
                "Weekly_Sales": "Avg weekly sales ($)"
            },
            template="plotly_white"
        )

    fig3.update_layout(height=450)
    st.plotly_chart(fig3, use_container_width=True)
    st.caption(
        "Each bubble is a store (size = total sales). "
        "Line = OLS trend across stores."
    )

# Chart 4: Holiday effect and seasonality
st.subheader("4. Drill-down: Holiday Effect and Seasonality")

c3, c4 = st.columns(2)

with c3:
    fig4 = px.box(
        filtered,
        x="Holiday",
        y="Weekly_Sales",
        color="Holiday",
        points="outliers",
        color_discrete_sequence=[WALMART_BLUE, YELLOW],
        labels={
            "Weekly_Sales": "Weekly sales ($)",
            "Holiday": ""
        },
        template="plotly_white"
    )

    fig4.update_layout(height=400, showlegend=False)
    st.plotly_chart(fig4, use_container_width=True)

with c4:
    seas = filtered.groupby("Month", as_index=False)["Weekly_Sales"].mean()
    seas["Month_Name"] = pd.to_datetime(
        seas["Month"], format="%m"
    ).dt.strftime("%b")

    fig5 = px.bar(
        seas,
        x="Month_Name",
        y="Weekly_Sales",
        color="Weekly_Sales",
        color_continuous_scale=[
            [0, LIGHT_BLUE],
            [0.5, CYAN],
            [1, WALMART_BLUE]
        ],
        labels={
            "Weekly_Sales": "Avg weekly sales ($)",
            "Month_Name": ""
        },
        template="plotly_white"
    )

    fig5.update_layout(height=400, coloraxis_showscale=False)
    st.plotly_chart(fig5, use_container_width=True)

# Store scorecard
st.subheader("🏆 Store Scorecard")

board = sc.copy()
board["Store"] = "Store " + board["Store"].astype(str)

st.dataframe(
    board[
        [
            "Store",
            "Total_Sales",
            "Avg_Weekly_Sales",
            "Volatility",
            "Avg_Unemployment",
            "Monthly_Trend"
        ]
    ],
    use_container_width=True,
    hide_index=True,
    column_config={
        "Total_Sales": st.column_config.ProgressColumn(
            "Total sales ($)",
            format="$%.0f",
            min_value=0,
            max_value=float(board["Total_Sales"].max())
        ),
        "Avg_Weekly_Sales": st.column_config.NumberColumn(
            "Avg weekly ($)", format="$%.0f"
        ),
        "Volatility": st.column_config.NumberColumn(
            "Volatility (CV %)", format="%.1f"
        ),
        "Avg_Unemployment": st.column_config.NumberColumn(
            "Unemployment %", format="%.2f"
        ),
        "Monthly_Trend": st.column_config.LineChartColumn(
            "Last 12 mo ($M)"
        )
    }
)

# Download filtered data
export = filtered.drop(columns=["YearMonth"]).copy()
export["Date"] = export["Date"].dt.strftime("%Y-%m-%d")

st.download_button(
    "⬇️ Download Filtered Data (CSV)",
    export.to_csv(index=False).encode("utf-8"),
    file_name="walmart_filtered.csv",
    mime="text/csv"
)

st.caption(f"{len(filtered):,} rows shown out of {len(df):,}.")