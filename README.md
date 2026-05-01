# 📈 Automated Market Risk & Performance Dashboard

Interactive multi-page Streamlit application for analyzing price trends, returns, risk metrics, and anomaly insights across financial assets (ETFs and stocks).

---
## 🚀 Live Demo

👉 https://market-risk-performance-dashboard.streamlit.app/

## 🔍 Overview

This project combines an **automated data pipeline** with a **user-facing analytics dashboard**.

* The pipeline processes historical market data and generates:

  * Cleaned datasets
  * KPI summaries (YTD Return, Volatility, Max Drawdown)
  * Anomaly detection results
  * Report-style charts

* The Streamlit app consumes these outputs and provides:

  * Interactive filtering by asset and date range
  * Performance visualization
  * Risk analysis
  * Anomaly exploration
  * Data validation tools

---

## 🧠 Key Features

### 📊 Interactive Dashboard

* Asset selection (ETFs and stocks)
* Flexible date filtering (custom + quick periods)
* Dynamic performance charts (price, daily returns, monthly returns)

### 📈 Risk & Performance Metrics

* YTD Return
* Annualized Volatility
* Maximum Drawdown

### 🚨 Anomaly Detection

* Summary of unusual return events
* Identification of extreme drawdowns and positive jumps

### 🧪 Data Explorer

* Access to raw and processed datasets
* First/last row inspection for validation

### 🖼️ Pipeline Report Visuals

* Cumulative returns
* Drawdown curves
* Rolling volatility
* Monthly heatmaps

---

## 🏗️ Project Structure

```
market-risk-performance-dashboard/
│
├── app.py
├── pages/
│   ├── 1_Anomaly_Detection.py
│   ├── 2_Data_Explorer.py
│   ├── 3_Pipeline_Charts.py
│
├── data/
│   ├── etf_clean_close.csv
│   ├── etf_daily_returns.csv
│   ├── etf_monthly_returns.csv
│   ├── KPI_Summary.xlsx
│   ├── Anomaly_Summary.xlsx
│
├── output/
│   └── charts/
│       ├── cumulative_returns.png
│       ├── drawdown_curves.png
│       ├── rolling_volatility_30d.png
│       ├── monthly_heatmaps.png
│
├── requirements.txt
└── README.md
```

---

## ⚙️ Installation

Clone the repository:

```
git clone <https://github.com/MayeDiaz818/market-risk-performance-dashboard.git>
cd market-risk-performance-dashboard
```

Create virtual environment:

```
python3 -m venv .venv
source .venv/bin/activate
```

Install dependencies:

```
python3 -m pip install -r requirements.txt
```

Run the app:

```
python3 -m streamlit run app.py
```

---

## 🚀 Deployment

This app can be deployed using **Streamlit Community Cloud**.

---

## 💡 Key Learnings

* Designing end-to-end data workflows (pipeline → dashboard)
* Building interactive analytics applications
* Combining precomputed metrics with dynamic filtering
* Structuring multi-page Streamlit apps for usability

---

## 👩‍💻 Author

Mayerlin
Data Analyst | Python | Power BI | SQL | Financial Analytics
