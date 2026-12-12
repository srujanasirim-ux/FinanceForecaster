
import streamlit as st
import pandas as pd
import numpy as np
import yfinance as yf
import matplotlib.pyplot as plt
import joblib
import json

from pathlib import Path
from sklearn.metrics import mean_absolute_error, mean_squared_error

# --------------------------------------------------
# 1. PAGE CONFIGURATION
# --------------------------------------------------

BASE_DIR = Path(__file__).resolve().parent
MODEL_DIR = BASE_DIR / "models"

st.set_page_config(
    page_title="FinanceForecaster",
    page_icon="📈",
    layout="wide"
)

# --------------------------------------------------
# 2. CUSTOM CSS
# --------------------------------------------------

st.markdown("""
<style>
.stApp {
    background-color: #0e1117;
    color: white;
}

h1, h2, h3 {
    color: #00e676;
}

div[data-testid="stMetric"] {
    background-color: #1b2533;
    padding: 18px;
    border-radius: 12px;
    border: 1px solid #263849;
}

div[data-testid="stMetricValue"] {
    color: #00e676;
}

.stSelectbox label, .stDateInput label {
    color: white;
}
</style>
""", unsafe_allow_html=True)

# --------------------------------------------------
# 3. HEADER
# --------------------------------------------------

st.title("📈 FinanceForecaster")
st.subheader("Algorithmic Market & Crypto Trend Engine")

st.markdown(
    "Analyze stock market trends, moving averages, "
    "trading signals and next-day price predictions."
)

st.divider()

# --------------------------------------------------
# 4. STOCK SELECTION
# --------------------------------------------------

tickers = ["AAPL", "MSFT", "TSLA"]

selected_stock = st.sidebar.selectbox(
    "Select Stock",
    tickers
)

st.sidebar.markdown("### Dashboard Information")
st.sidebar.write("Data Source: Yahoo Finance")
st.sidebar.write("Model: Linear Regression")
st.sidebar.write("Forecast: Next Trading Day")

# --------------------------------------------------
# 5. LOAD TRAINED MODEL
# --------------------------------------------------

@st.cache_resource
def load_model(ticker):
    model_path = MODEL_DIR / f"{ticker}_model.pkl"
    return joblib.load(model_path)


@st.cache_data
def load_metrics():
    metrics_path = MODEL_DIR / "metrics.json"

    with open(metrics_path, "r") as file:
        return json.load(file)


# --------------------------------------------------
# 6. FETCH STOCK DATA
# --------------------------------------------------

@st.cache_data(ttl=900)
def get_stock_data(ticker):

    df = yf.download(
        ticker,
        period="2y",
        interval="1d",
        auto_adjust=False,
        progress=False
    )

    if df.empty:
        raise ValueError("No stock data received.")

    # Handle yfinance MultiIndex columns
    if isinstance(df.columns, pd.MultiIndex):
        df.columns = df.columns.get_level_values(0)

    if "Close" not in df.columns:
        raise ValueError("Closing price is unavailable.")

    df = df[["Close"]].copy()

    df["return_1d"] = df["Close"].pct_change()
    df["ma_20"] = df["Close"].rolling(20).mean()
    df["ma_50"] = df["Close"].rolling(50).mean()
    df["lag_1"] = df["Close"].shift(1)

    df["signal"] = np.where(
        df["ma_20"] > df["ma_50"],
        "Bullish",
        np.where(
            df["ma_20"] < df["ma_50"],
            "Bearish",
            "Neutral"
        )
    )

    df = df.dropna()

    return df


# --------------------------------------------------
# 7. DISPLAY STOCK DATA
# --------------------------------------------------

try:

    stock_df = get_stock_data(selected_stock)

    if stock_df.empty:
        st.error("Not enough historical data to calculate indicators.")
        st.stop()

    latest = stock_df.iloc[-1]

    current_price = float(latest["Close"])

    st.subheader(f"{selected_stock} Stock Overview")

    # --------------------------------------------------
    # 8. KEY METRICS
    # --------------------------------------------------

    col1, col2, col3, col4 = st.columns(4)

    col1.metric(
        "Latest Closing Price",
        f"${current_price:.2f}"
    )

    col2.metric(
        "20-Day Moving Average",
        f"${latest['ma_20']:.2f}"
    )

    col3.metric(
        "50-Day Moving Average",
        f"${latest['ma_50']:.2f}"
    )

    col4.metric(
        "Latest Daily Return",
        f"{latest['return_1d'] * 100:.2f}%"
    )

    st.divider()

    # --------------------------------------------------
    # 9. DATE RANGE SELECTION
    # --------------------------------------------------

    st.subheader("📅 Select Date Range")

    min_date = stock_df.index.min().date()
    max_date = stock_df.index.max().date()

    date_range = st.date_input(
        "Choose analysis period",
        value=(min_date, max_date),
        min_value=min_date,
        max_value=max_date
    )

    if isinstance(date_range, (tuple, list)) and len(date_range) == 2:

        start_date, end_date = date_range

        filtered_df = stock_df.loc[
            (stock_df.index.date >= start_date) &
            (stock_df.index.date <= end_date)
        ]

    else:
        filtered_df = stock_df

    if filtered_df.empty:
        st.warning("No stock records available for this date range.")
        st.stop()

    # --------------------------------------------------
    # 10. STOCK PRICE CHART
    # --------------------------------------------------

    st.subheader("📊 Stock Price Analysis")

    fig, ax = plt.subplots(figsize=(13, 5))

    ax.plot(
        filtered_df.index,
        filtered_df["Close"],
        label="Closing Price",
        linewidth=2
    )

    ax.plot(
        filtered_df.index,
        filtered_df["ma_20"],
        label="MA 20",
        linestyle="--"
    )

    ax.plot(
        filtered_df.index,
        filtered_df["ma_50"],
        label="MA 50",
        linestyle=":"
    )

    ax.set_title(f"{selected_stock} Price and Moving Averages")
    ax.set_xlabel("Date")
    ax.set_ylabel("Price (USD)")
    ax.legend()
    ax.grid(alpha=0.3)

    fig.tight_layout()

    st.pyplot(fig)
    plt.close(fig)

    # --------------------------------------------------
    # 11. BULLISH AND BEARISH SIGNALS
    # --------------------------------------------------

    st.divider()
    st.subheader("📈 Market Signal Analysis")

    bullish_count = int(
        (filtered_df["signal"] == "Bullish").sum()
    )

    bearish_count = int(
        (filtered_df["signal"] == "Bearish").sum()
    )

    neutral_count = int(
        (filtered_df["signal"] == "Neutral").sum()
    )

    col1, col2, col3 = st.columns(3)

    col1.metric("Bullish Days", bullish_count)
    col2.metric("Bearish Days", bearish_count)
    col3.metric("Neutral Days", neutral_count)

    st.write(
        "Latest Moving Average Signal:",
        latest["signal"]
    )

    # --------------------------------------------------
    # 12. NEXT-DAY PRICE PREDICTION
    # --------------------------------------------------

    st.divider()
    st.subheader("🤖 Next-Day Price Prediction")

    model = load_model(selected_stock)

    features = ["ma_20", "ma_50", "return_1d", "lag_1"]

    latest_features = stock_df[features].iloc[[-1]]

    predicted_price = float(
        model.predict(latest_features)[0]
    )

    baseline_price = current_price

    difference = predicted_price - baseline_price

    percentage_change = (
        difference / baseline_price
    ) * 100

    col1, col2, col3 = st.columns(3)

    col1.metric(
        "Predicted Next-Day Close",
        f"${predicted_price:.2f}"
    )

    col2.metric(
        "Naive Baseline",
        f"${baseline_price:.2f}"
    )

    col3.metric(
        "Predicted Change",
        f"{percentage_change:.2f}%"
    )

    st.caption(
        "Prediction is generated using the trained Week 3 "
        "Linear Regression model. The baseline assumes the "
        "next closing price equals the latest closing price."
    )

    # --------------------------------------------------
    # 13. MODEL PERFORMANCE
    # --------------------------------------------------

    st.divider()
    st.subheader("📉 Model Performance")

    all_metrics = load_metrics()

    selected_metrics = next(
        (
            item for item in all_metrics
            if item["Ticker"] == selected_stock
        ),
        None
    )

    if selected_metrics is not None:

        col1, col2 = st.columns(2)

        col1.metric(
            "Model MAE",
            f"{selected_metrics['Model MAE']:.4f}"
        )

        col2.metric(
            "Model RMSE",
            f"{selected_metrics['Model RMSE']:.4f}"
        )

        st.write("### Model vs Naive Baseline")

        comparison_df = pd.DataFrame({
            "Metric": ["MAE", "RMSE"],
            "Linear Regression": [
                selected_metrics["Model MAE"],
                selected_metrics["Model RMSE"]
            ],
            "Naive Baseline": [
                selected_metrics["Baseline MAE"],
                selected_metrics["Baseline RMSE"]
            ]
        })

        st.dataframe(
            comparison_df,
            use_container_width=True,
            hide_index=True
        )

    else:
        st.warning("Model evaluation metrics are unavailable.")

    # --------------------------------------------------
    # 14. DISCLAIMER
    # --------------------------------------------------

    st.divider()

    st.warning(
        "DISCLAIMER: This application is developed for "
        "educational purposes only. Stock price predictions "
        "are estimates and should not be treated as financial "
        "advice or guaranteed future prices."
    )

    st.success("Dashboard loaded successfully!")

except Exception as error:

    st.error(f"Unable to load dashboard: {error}")

    st.info(
        "Check your internet connection, model files, "
        "and installed Python libraries."
    )
