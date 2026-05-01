import streamlit as st
import pandas as pd

# =========================
# PAGE CONFIGURATION
# =========================
st.set_page_config(
    page_title="Data Explorer",
    page_icon="📊",
    layout="wide"
)

st.title("📊 Data Explorer")
st.write(
    "Review raw and transformed time series data used across the analytics workflow."
)

# =========================
# DATA LOADING
# =========================
@st.cache_data
def load_data():
    close_df = pd.read_csv("data/etf_clean_close.csv", index_col=0)
    daily_df = pd.read_csv("data/etf_daily_returns.csv", index_col=0)
    monthly_df = pd.read_csv("data/etf_monthly_returns.csv", index_col=0)

    close_df.index = pd.to_datetime(close_df.index)
    daily_df.index = pd.to_datetime(daily_df.index)
    monthly_df.index = pd.to_datetime(monthly_df.index)

    return close_df, daily_df, monthly_df


close_df, daily_df, monthly_df = load_data()

# =========================
# SIDEBAR FILTERS
# =========================
st.sidebar.header("Filters")

available_assets = close_df.columns.tolist()

selected_assets = st.sidebar.multiselect(
    "Select Assets",
    options=available_assets,
    default=available_assets[:3]
)

rows_to_show = st.sidebar.slider(
    "Rows to display",
    min_value=5,
    max_value=100,
    value=20,
    step=5
)

view_option = st.sidebar.selectbox(
    "View mode",
    ["First rows", "Last rows"]
)

# =========================
# DATA FILTERING
# =========================
if selected_assets:
    filtered_close = close_df[selected_assets]
    filtered_daily = daily_df[selected_assets]
    filtered_monthly = monthly_df[selected_assets]
else:
    filtered_close = pd.DataFrame()
    filtered_daily = pd.DataFrame()
    filtered_monthly = pd.DataFrame()

# =========================
# DATASET OVERVIEW
# =========================
st.subheader("Dataset Overview")

col1, col2, col3 = st.columns(3)
col1.metric("Close Price Rows", filtered_close.shape[0])
col2.metric("Daily Return Rows", filtered_daily.shape[0])
col3.metric("Monthly Return Rows", filtered_monthly.shape[0])

st.info(
    "This page is intended for data validation and exploration. "
    "Use it to inspect the pipeline outputs before interpreting the dashboard visuals."
)

# =========================
# DATA DISPLAY
# =========================
st.subheader("Dataset Tables")

tab1, tab2, tab3 = st.tabs(["Close Prices", "Daily Returns", "Monthly Returns"])


def display_data(df):
    if df.empty:
        st.warning("No data available.")
        return

    if view_option == "First rows":
        st.dataframe(df.head(rows_to_show), use_container_width=True)
    else:
        st.dataframe(df.tail(rows_to_show), use_container_width=True)


with tab1:
    display_data(filtered_close)

with tab2:
    display_data(filtered_daily)

with tab3:
    display_data(filtered_monthly)
