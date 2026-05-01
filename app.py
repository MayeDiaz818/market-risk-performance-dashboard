import streamlit as st
import pandas as pd
import plotly.express as px

# =========================
# PAGE CONFIGURATION
# =========================
st.set_page_config(
    page_title="Automated Market Risk & Performance Dashboard",
    page_icon="📈",
    layout="wide"
)

st.title("📈 Automated Market Risk & Performance Dashboard")
st.write(
    "Interactive dashboard for exploring price trends, returns, risk metrics, and anomaly insights across selected market assets."
)

# =========================
# PIPELINE CONFIGURATION
# =========================
CONFIG_ASSETS = ["BTCC-B.TO", "ETHH-B.TO", "XIC.TO", "PLTR", "NVDA"]
START_DATE = "2022-01-01"
END_DATE = "today"

# =========================
# DATA LOADING
# =========================
@st.cache_data
def load_data():
    close_df = pd.read_csv("data/etf_clean_close.csv", index_col=0)
    daily_df = pd.read_csv("data/etf_daily_returns.csv", index_col=0)
    monthly_df = pd.read_csv("data/etf_monthly_returns.csv", index_col=0)
    kpi_df = pd.read_excel("data/KPI_Summary.xlsx")

    close_df.index = pd.to_datetime(close_df.index)
    daily_df.index = pd.to_datetime(daily_df.index)
    monthly_df.index = pd.to_datetime(monthly_df.index)

    return close_df, daily_df, monthly_df, kpi_df


close_df, daily_df, monthly_df, kpi_df = load_data()

# =========================
# AVAILABLE ASSETS
# =========================
available_tickers = close_df.columns.tolist()
default_tickers = [ticker for ticker in CONFIG_ASSETS if ticker in available_tickers]

if not default_tickers:
    default_tickers = available_tickers[:3]

# =========================
# SIDEBAR FILTERS
# =========================
st.sidebar.header("Filters")

selected_tickers = st.sidebar.multiselect(
    "Select Assets",
    options=available_tickers,
    default=default_tickers
)

period_option = st.sidebar.selectbox(
    "Quick period",
    options=["Custom", "1M", "3M", "6M", "YTD", "1Y", "All"],
    index=0
)

max_date = close_df.index.max().date()
min_date = close_df.index.min().date()

if period_option == "1M":
    default_start = (close_df.index.max() - pd.DateOffset(months=1)).date()
    default_end = max_date
elif period_option == "3M":
    default_start = (close_df.index.max() - pd.DateOffset(months=3)).date()
    default_end = max_date
elif period_option == "6M":
    default_start = (close_df.index.max() - pd.DateOffset(months=6)).date()
    default_end = max_date
elif period_option == "YTD":
    default_start = pd.Timestamp(close_df.index.max().year, 1, 1).date()
    default_end = max_date
elif period_option == "1Y":
    default_start = (close_df.index.max() - pd.DateOffset(years=1)).date()
    default_end = max_date
elif period_option == "All":
    default_start = min_date
    default_end = max_date
else:
    default_start = min_date
    default_end = max_date

date_range = st.sidebar.date_input(
    "Select date range",
    value=(default_start, default_end),
    min_value=min_date,
    max_value=max_date
)

# =========================
# PORTFOLIO CONFIGURATION OVERVIEW
# =========================
st.subheader("Portfolio Configuration Overview")

col1, col2 = st.columns(2)
col1.metric("Configured Assets", len(CONFIG_ASSETS))
col2.metric("Available Tickers", len(available_tickers))

st.markdown(f"**Configured Analysis Period:** {START_DATE} to {END_DATE}")

with st.expander("View configured assets"):
    st.write(CONFIG_ASSETS)

# =========================
# KPI DISPLAY
# =========================
st.subheader("Performance Snapshot")

if selected_tickers:
    kpi_filtered = kpi_df[kpi_df["ETF"].isin(selected_tickers)].copy()

    if len(kpi_filtered) == 1:
        row = kpi_filtered.iloc[0]

        k1, k2, k3 = st.columns(3)

        k1.metric(
            "YTD Return",
            f"{row['YTD Return']:.2%}"
        )

        k2.metric(
            "Volatility (Annualized)",
            f"{row['Annualized Volatility']:.2%}"
        )

        k3.metric(
            "Max Drawdown",
            f"{row['Maximum Drawdown']:.2%}"
        )
    else:
        st.write("Multiple assets selected. Showing KPI comparison table.")
        st.dataframe(kpi_filtered, use_container_width=True)
else:
    st.warning("Select at least one asset to display KPIs.")

# =========================
# DATE FILTERING
# =========================
if isinstance(date_range, tuple) and len(date_range) == 2:
    start_date = pd.to_datetime(date_range[0])
    end_date = pd.to_datetime(date_range[1])
else:
    start_date = pd.to_datetime(min_date)
    end_date = pd.to_datetime(max_date)

# =========================
# DATA FILTERING
# =========================
if selected_tickers:
    filtered_close = close_df.loc[
        (close_df.index >= start_date) & (close_df.index <= end_date),
        selected_tickers
    ]
    filtered_daily = daily_df.loc[
        (daily_df.index >= start_date) & (daily_df.index <= end_date),
        selected_tickers
    ]
    filtered_monthly = monthly_df.loc[
        (monthly_df.index >= start_date) & (monthly_df.index <= end_date),
        selected_tickers
    ]
else:
    filtered_close = pd.DataFrame()
    filtered_daily = pd.DataFrame()
    filtered_monthly = pd.DataFrame()

# =========================
# CHARTS
# =========================
st.subheader("Interactive Performance Trends")

chart_tab1, chart_tab2, chart_tab3 = st.tabs(
    ["Close Prices", "Daily Returns", "Monthly Returns"]
)

with chart_tab1:
    if not filtered_close.empty:
        close_long = filtered_close.reset_index().melt(
            id_vars=filtered_close.index.name or "index",
            var_name="Ticker",
            value_name="Close Price"
        )

        close_long = close_long.rename(
            columns={close_long.columns[0]: "Date"}
        )

        fig_close = px.line(
            close_long,
            x="Date",
            y="Close Price",
            color="Ticker",
            title="Asset Close Price Trend"
        )

        st.plotly_chart(fig_close, use_container_width=True)
    else:
        st.warning("No close price data available for the selected filters.")

with chart_tab2:
    if not filtered_daily.empty:
        daily_long = filtered_daily.reset_index().melt(
            id_vars=filtered_daily.index.name or "index",
            var_name="Ticker",
            value_name="Daily Return"
        )

        daily_long = daily_long.rename(
            columns={daily_long.columns[0]: "Date"}
        )

        fig_daily = px.line(
            daily_long,
            x="Date",
            y="Daily Return",
            color="Ticker",
            title="Daily Returns Trend"
        )

        st.plotly_chart(fig_daily, use_container_width=True)
    else:
        st.warning("No daily return data available for the selected filters.")

with chart_tab3:
    if not filtered_monthly.empty:
        monthly_long = filtered_monthly.reset_index().melt(
            id_vars=filtered_monthly.index.name or "index",
            var_name="Ticker",
            value_name="Monthly Return"
        )

        monthly_long = monthly_long.rename(
            columns={monthly_long.columns[0]: "Date"}
        )

        fig_monthly = px.line(
            monthly_long,
            x="Date",
            y="Monthly Return",
            color="Ticker",
            title="Monthly Returns Trend"
        )

        st.plotly_chart(fig_monthly, use_container_width=True)
    else:
        st.warning("No monthly return data available for the selected filters.")

# =========================
# FILTERED DATASET SUMMARY
# =========================
st.subheader("Filtered Dataset Summary")

c1, c2, c3 = st.columns(3)
c1.metric("Close Rows", filtered_close.shape[0])
c2.metric("Daily Rows", filtered_daily.shape[0])
c3.metric("Monthly Rows", filtered_monthly.shape[0])

if selected_tickers:
    st.write(f"Selected Assets: {', '.join(selected_tickers)}")
    st.write(f"Selected Date Range: {start_date.date()} to {end_date.date()}")
else:
    st.warning("Please select at least one asset.")