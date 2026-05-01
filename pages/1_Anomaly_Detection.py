import streamlit as st
import pandas as pd

# =========================
# PAGE CONFIGURATION
# =========================
st.set_page_config(
    page_title="Anomaly Insights",
    page_icon="🚨",
    layout="wide"
)

st.title("🚨 Anomaly Insights")
st.write(
    "Explore unusual return behavior identified by the automated market analytics pipeline."
)

# =========================
# DATA LOADING
# =========================
@st.cache_data
def load_anomaly_data():
    anomaly_df = pd.read_excel("data/Anomaly_Summary.xlsx")
    return anomaly_df

anomaly_df = load_anomaly_data()

# =========================
# SIDEBAR FILTERS
# =========================
st.sidebar.header("Filters")

available_assets = anomaly_df["ETF"].dropna().unique().tolist()

selected_assets = st.sidebar.multiselect(
    "Select Assets",
    options=available_assets,
    default=available_assets
)

# =========================
# DATA FILTERING
# =========================
if selected_assets:
    anomaly_filtered = anomaly_df[anomaly_df["ETF"].isin(selected_assets)].copy()
else:
    anomaly_filtered = pd.DataFrame()

# =========================
# OVERVIEW METRICS
# =========================
st.subheader("Anomaly Overview")

if not anomaly_filtered.empty:
    total_anomalies = anomaly_filtered["# Anomalies"].sum()
    top_etf_row = anomaly_filtered.loc[anomaly_filtered["# Anomalies"].idxmax()]
    worst_drop_row = anomaly_filtered.loc[
        anomaly_filtered["Worst Drawdown Return"].idxmin()
    ]

    col1, col2, col3 = st.columns(3)

    col1.metric("Total Anomalies", f"{int(total_anomalies)}")
    col2.metric(
        "Highest Anomaly Count",
        f"{top_etf_row['ETF']} ({int(top_etf_row['# Anomalies'])})"
    )
    col3.metric(
        "Worst Drawdown Return",
        f"{worst_drop_row['Worst Drawdown Return']:.2%}"
    )
    st.info(
        "Anomalies represent unusual return movements detected by the pipeline. "
        "They can help identify periods of market stress, sharp rebounds, or abnormal volatility."
    )
else:
    st.warning("Please select at least one asset.")

# =========================
# ANOMALY TABLE
# =========================
st.subheader("Anomaly Summary Table")

if not anomaly_filtered.empty:
    display_df = anomaly_filtered.copy()

    display_df["Worst Drawdown Return"] = display_df["Worst Drawdown Return"].map(
        lambda x: f"{x:.2%}"
    )
    display_df["Largest Positive Return"] = display_df["Largest Positive Return"].map(
        lambda x: f"{x:.2%}"
    )

    display_df["Date of Worst Drop"] = pd.to_datetime(
        display_df["Date of Worst Drop"]
    ).dt.date
    display_df["Date of Largest Jump"] = pd.to_datetime(
        display_df["Date of Largest Jump"]
    ).dt.date

    st.dataframe(display_df, use_container_width=True)
else:
    st.info("No anomaly data available for the selected assets.")