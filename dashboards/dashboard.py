
import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
from matplotlib.ticker import FuncFormatter
from pathlib import Path

# ==========================================
# 1. PAGE CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="Superstore Sales Dashboard",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# ==========================================
# 2. COMPACT DASHBOARD STYLING
# ==========================================

st.markdown("""
<style>
    .block-container {
        padding-top: 0.5rem;
        padding-bottom: 0rem;
        padding-left: 1.5rem;
        padding-right: 1.5rem;
        max-width: 100%;
    }

    div[data-testid="stVerticalBlock"] {
        gap: 0.35rem;
    }

    div[data-testid="stMetric"] {
        padding: 8px 12px;
        border-radius: 8px;
    }

    div[data-testid="stMetricLabel"] {
        font-size: 13px;
    }

    div[data-testid="stMetricValue"] {
        font-size: 23px;
    }

    h1 {
        margin-bottom: 0px;
    }

    h2, h3 {
        margin-top: 0.2rem;
        margin-bottom: 0.2rem;
    }

    [data-testid="stHeader"] {
        height: 2rem;
    }

    footer {
        visibility: hidden;
    }
</style>
""", unsafe_allow_html=True)

# ==========================================
# 3. LOAD DATA
# ==========================================

file_path = Path("data/processed/cleaned_superstore.csv")

try:
    df = pd.read_csv(
        file_path,
        parse_dates=["order_date", "ship_date"]
    )
except FileNotFoundError:
    st.error(
        "Dataset not found. Check that "
        "data/processed/cleaned_superstore.csv exists."
    )
    st.stop()

# ==========================================
# 4. SIDEBAR FILTERS
# ==========================================

st.sidebar.title("Dashboard Controls")

years = sorted(df["order_date"].dt.year.dropna().unique())

selected_year = st.sidebar.selectbox(
    "Select Year",
    ["All"] + years
)

regions = sorted(df["region"].dropna().unique())

selected_region = st.sidebar.selectbox(
    "Select Region",
    ["All"] + regions
)

categories = sorted(df["category"].dropna().unique())

selected_category = st.sidebar.selectbox(
    "Select Category",
    ["All"] + categories
)

# ==========================================
# 5. APPLY FILTERS
# ==========================================

filtered_df = df.copy()

if selected_year != "All":
    filtered_df = filtered_df[
        filtered_df["order_date"].dt.year == selected_year
    ]

if selected_region != "All":
    filtered_df = filtered_df[
        filtered_df["region"] == selected_region
    ]

if selected_category != "All":
    filtered_df = filtered_df[
        filtered_df["category"] == selected_category
    ]

st.sidebar.success(
    f"{len(filtered_df):,} records selected"
)

# ==========================================
# 6. DASHBOARD HEADER
# ==========================================

# ==========================================
# 6. DASHBOARD HEADER
# ==========================================

st.markdown(
    """
    <div style="
        background: linear-gradient(110deg, #123456, #2471A3);
        padding: 30px 50px;
        border-radius: 10px;
        margin-bottom: 8px;
    ">
        <h1 style="
            color: white;
            font-size: 25px;
            margin: 0;
        ">
            📊 Superstore Sales Dashboard
        </h1>
        <p style="
            color: #EAF2F8;
            font-size: 13px;
            margin: 3px 0 0 0;
        ">
            Sales performance | Profitability |
            Product analysis | Regional performance
        </p>
    </div>
    """,
    unsafe_allow_html=True
)

# ==========================================
# 7. CALCULATE KPIs
# ==========================================

total_sales = filtered_df["sales"].sum()

total_profit = filtered_df["profit"].sum()

total_orders = filtered_df["order_id"].nunique()

profit_margin = (
    total_profit / total_sales * 100
    if total_sales != 0 else 0
)

# ==========================================
# 8. KPI CARDS
# ==========================================

kpi1, kpi2, kpi3, kpi4 = st.columns(4)

with kpi1:
    st.metric(
        " Total Sales",
        f"${total_sales:,.2f}",
        border=True
    )

with kpi2:
    st.metric(
        " Total Profit",
        f"${total_profit:,.2f}",
        border=True
    )

with kpi3:
    st.metric(
        " Total Orders",
        f"{total_orders:,}",
        border=True
    )

with kpi4:
    st.metric(
        " Profit Margin",
        f"{profit_margin:.2f}%",
        border=True
    )

# ==========================================
# 9. HANDLE EMPTY FILTER RESULTS
# ==========================================

if filtered_df.empty:

    st.warning(
        "No records match your selected filters. "
        "Please change the filters in the sidebar."
    )

else:

    # Currency formatter
    currency_format = FuncFormatter(
        lambda value, position: f"${value:,.0f}"
    )

    # ======================================
    # 10. FIRST ROW OF CHARTS
    # ======================================

    chart1, chart2 = st.columns(2)

    # --------------------------------------
    # CHART 1: MONTHLY SALES TREND
    # --------------------------------------

    with chart1:

        monthly_df = filtered_df.copy()

        monthly_df["year_month"] = (
            monthly_df["order_date"]
            .dt.to_period("M")
            .astype(str)
        )

        monthly_sales = (
            monthly_df.groupby("year_month")["sales"]
            .sum()
            .sort_index()
        )

        fig, ax = plt.subplots(figsize=(7, 2.2))

        ax.plot(
            monthly_sales.index,
            monthly_sales.values,
            marker="o",
            markersize=3,
            linewidth=1.8
        )

        ax.set_title(
            "Monthly Sales Trend",
            fontsize=11,
            fontweight="bold",
            pad=7
        )

        ax.set_xlabel("Month", fontsize=8)
        ax.set_ylabel("Sales ($)", fontsize=8)

        step = max(1, len(monthly_sales) // 6)

        positions = list(range(0, len(monthly_sales), step))

        ax.set_xticks(positions)

        ax.set_xticklabels(
            monthly_sales.index[positions],
            rotation=30,
            ha="right",
            fontsize=7
        )

        ax.tick_params(axis="y", labelsize=7)

        ax.yaxis.set_major_formatter(currency_format)

        ax.grid(
            axis="y",
            linestyle="--",
            alpha=0.3
        )

        fig.tight_layout(pad=1)

        st.pyplot(fig, use_container_width=True)

        plt.close(fig)

    # --------------------------------------
    # CHART 2: SALES BY CATEGORY
    # --------------------------------------

    with chart2:

        category_sales = (
            filtered_df.groupby("category")["sales"]
            .sum()
            .sort_values(ascending=False)
        )

        fig, ax = plt.subplots(figsize=(7, 2.2))

        category_sales.plot(
            kind="bar",
            ax=ax,
            width=0.55
        )

        ax.set_title(
            "Sales by Product Category",
            fontsize=11,
            fontweight="bold",
            pad=7
        )

        ax.set_xlabel("")
        ax.set_ylabel("Sales ($)", fontsize=8)

        ax.tick_params(
            axis="x",
            labelrotation=0,
            labelsize=8
        )

        ax.tick_params(axis="y", labelsize=7)

        ax.yaxis.set_major_formatter(currency_format)

        ax.grid(
            axis="y",
            linestyle="--",
            alpha=0.3
        )

        fig.tight_layout(pad=1)

        st.pyplot(fig, use_container_width=True)

        plt.close(fig)

    # ======================================
    # 11. SECOND ROW OF CHARTS
    # ======================================

    chart3, chart4 = st.columns(2)

    # --------------------------------------
    # CHART 3: PROFIT BY SUB-CATEGORY
    # --------------------------------------

    with chart3:

        subcategory_profit = (
            filtered_df.groupby("sub-category")["profit"]
            .sum()
            .sort_values(ascending=True)
        )

        fig, ax = plt.subplots(figsize=(7, 3.0))

        subcategory_profit.plot(
            kind="barh",
            ax=ax,
            width=0.65
        )

        ax.set_title(
            "Profit by Product Sub-category",
            fontsize=11,
            fontweight="bold",
            pad=7
        )

        ax.set_xlabel("Profit ($)", fontsize=8)
        ax.set_ylabel("")

        ax.axvline(
            x=0,
            color="black",
            linewidth=0.8,
            linestyle="--"
        )

        ax.xaxis.set_major_formatter(currency_format)

        ax.tick_params(
            axis="both",
            labelsize=7
        )

        ax.grid(
            axis="x",
            linestyle="--",
            alpha=0.3
        )

        fig.tight_layout(pad=1)

        st.pyplot(fig, use_container_width=True)

        plt.close(fig)

    # --------------------------------------
    # CHART 4: SALES BY REGION
    # --------------------------------------

    with chart4:

        region_sales = (
            filtered_df.groupby("region")["sales"]
            .sum()
            .sort_values(ascending=False)
        )

        fig, ax = plt.subplots(figsize=(7, 3.0))

        bars = ax.bar(
            region_sales.index,
            region_sales.values,
            width=0.55
        )

        ax.set_title(
            "Sales by Region",
            fontsize=11,
            fontweight="bold",
            pad=7
        )

        ax.set_xlabel("")
        ax.set_ylabel("Sales ($)", fontsize=8)

        ax.yaxis.set_major_formatter(currency_format)

        ax.tick_params(
            axis="both",
            labelsize=8
        )

        # Add readable values above each bar
        for bar in bars:
            height = bar.get_height()

            ax.annotate(
                f"${height:,.0f}",
                xy=(
                    bar.get_x() + bar.get_width() / 2,
                    height
                ),
                xytext=(0, 3),
                textcoords="offset points",
                ha="center",
                fontsize=7
            )

        ax.grid(
            axis="y",
            linestyle="--",
            alpha=0.3
        )

        ax.margins(y=0.15)

        fig.tight_layout(pad=1)

        st.pyplot(fig, use_container_width=True)

        plt.close(fig)

# ==========================================
# 12. FOOTER
# ==========================================

st.markdown("""
<div style="
    text-align: center;
    color: gray;
    font-size: 11px;
    padding: 3px;
">
    Superstore Sales Analysis |
    Python • Pandas • Matplotlib • Streamlit
</div>
""", unsafe_allow_html=True)
