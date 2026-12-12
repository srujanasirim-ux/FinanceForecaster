# FinanceForecaster – Stock Market Analysis & Prediction

## Project Overview

FinanceForecaster is a beginner-friendly stock market data analysis and prediction project developed as part of the SkillMe Data Science Internship.

The project analyzes historical stock market data for Apple (AAPL), Microsoft (MSFT) and Tesla (TSLA) using Python, Pandas, Machine Learning and Streamlit.

It includes data collection, exploratory data analysis, feature engineering, predictive model development, model evaluation and an interactive web dashboard.

## Project Objectives

- Collect historical stock market data.
- Perform data cleaning and preprocessing.
- Analyze stock price movements and daily returns.
- Calculate moving averages and historical volatility.
- Perform feature engineering.
- Train and evaluate machine learning models.
- Generate next-day stock price predictions.
- Build an interactive Streamlit dashboard.

## Stocks Analysed

- **AAPL** – Apple
- **MSFT** – Microsoft
- **TSLA** – Tesla

## Technologies Used

- Python
- Pandas
- NumPy
- Matplotlib
- yfinance
- Scikit-learn
- Joblib
- Streamlit
- Jupyter Notebook

## Weekly Project Progress

### Week 1 – Stock Market Data Collection and Exploratory Data Analysis

- Downloaded approximately two years of historical stock market data.
- Explored stock price DataFrames.
- Checked for missing values.
- Visualized adjusted closing prices.
- Calculated daily percentage returns.
- Generated a histogram of Apple's daily returns.
- Calculated 20-day and 50-day moving averages.
- Compared historical stock volatility.
- Exported processed stock data.

### Week 2 – Data Preprocessing and Feature Engineering

- Worked with the historical stock datasets for AAPL, MSFT and TSLA.
- Prepared stock data for further analysis and machine learning.
- Generated and worked with engineered stock features.
- Saved processed datasets in CSV format for subsequent model development.

### Week 3 – Machine Learning Model Development

- Developed Linear Regression models for stock price prediction.
- Trained separate models for AAPL, MSFT and TSLA.
- Saved trained models using Joblib.
- Evaluated model performance using Mean Absolute Error (MAE) and Root Mean Squared Error (RMSE).
- Compared model performance against a Naive Baseline.
- Saved model features and evaluation metrics in JSON files.

### Week 4 – Interactive Streamlit Dashboard

- Developed an interactive web dashboard using Streamlit.
- Integrated the trained machine learning models.
- Added stock selection for AAPL, MSFT and TSLA.
- Displayed latest closing prices and moving averages.
- Implemented date range selection.
- Visualized stock prices with 20-day and 50-day moving averages.
- Displayed bullish, bearish and neutral market signals based on moving averages.
- Generated next-trading-day price predictions.
- Displayed model evaluation metrics and baseline comparisons.
- Added a financial disclaimer.

## Project Structure

```text
FinanceForecaster/
│
├── FinanceForecaster_Week1.ipynb
├── FinanceForecaster_Week2.ipynb
├── app.py
├── requirements.txt
├── README.md
│
├── AAPL_features.csv
├── MSFT_features.csv
├── TSLA_features.csv
│
└── models/
    ├── AAPL_model.pkl
    ├── MSFT_model.pkl
    ├── TSLA_model.pkl
    ├── features.json
    └── metrics.json
```

*Note: The folder structure above describes the main project files. Adjust the filenames to match your actual repository.*

## Installation

Install the required Python libraries:

```bash
pip install pandas numpy matplotlib yfinance scikit-learn joblib streamlit
```

Alternatively, install all dependencies using:

```bash
pip install -r requirements.txt
```

## How to Run

### Run the Jupyter Notebook

1. Open the project folder.
2. Start Jupyter Notebook:

```bash
jupyter notebook
```

3. Open the required weekly notebook.
4. Run the cells sequentially.

### Run the Streamlit Dashboard

1. Open the project folder in VS Code.
2. Open the terminal.
3. Run:

```bash
python -m streamlit run app.py
```

4. Open the local URL displayed in the terminal, usually:

```text
http://localhost:8501
```

5. Select AAPL, MSFT or TSLA from the sidebar to explore the dashboard.

## Model Evaluation

The machine learning models are evaluated using:

- **MAE (Mean Absolute Error):** Measures the average absolute prediction error.
- **RMSE (Root Mean Squared Error):** Measures prediction error while giving greater weight to larger errors.

The Linear Regression models are also compared against a Naive Baseline to understand their predictive performance.

## Dashboard Features

- Stock selection
- Historical price analysis
- Moving average visualization
- Date range filtering
- Market signal analysis
- Next-day price prediction
- Model performance comparison

## Disclaimer

This project is developed for educational and learning purposes only. Stock price predictions are estimates and should not be considered financial advice or guaranteed future prices. Past stock market performance does not guarantee future results.
