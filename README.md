# FinanceForecaster - Week 1

## Project Overview
FinanceForecaster is a beginner-friendly stock market data analysis project developed as part of the SkillMe Data Science Internship. It explores historical daily stock-price data for Apple, Microsoft and Tesla using Python.

## Objective
Download approximately two years of historical stock-price data and explore price movements, daily returns, moving averages and historical volatility.

## Stocks Analysed
- **AAPL** - Apple
- **MSFT** - Microsoft
- **TSLA** - Tesla

## Technologies Used
- Python
- Pandas
- yfinance
- Matplotlib
- Jupyter Notebook

## What the Notebook Covers
1. Download historical daily stock data for all three tickers.
2. Inspect the DataFrames and check for missing values.
3. Plot adjusted closing prices for comparison.
4. Calculate daily percentage returns.
5. Visualize the distribution of Apple's daily returns with a histogram.
6. Calculate and plot 20-day and 50-day moving averages.
7. Compare historical daily volatility using the standard deviation of daily returns.
8. Generate a summary of the downloaded data and export processed data to CSV files.

## Files
- `FinanceForecaster_Week1.ipynb` - Main Jupyter Notebook containing the analysis and explanations.
- `README.md` - Project overview and instructions.
- `data/` - Created automatically when the notebook's export cell is run; contains one CSV file for each stock.

## Installation
Run this command in a terminal or a Jupyter Notebook cell (prefix it with `!` inside a notebook):

```bash
pip install yfinance pandas matplotlib notebook
```

## How to Run
1. Open a terminal in the project folder.
2. Start Jupyter Notebook:

   ```bash
   jupyter notebook
   ```

3. Open `FinanceForecaster_Week1.ipynb`.
4. Choose **Kernel -> Restart Kernel and Run All Cells** (or **Run All**) to execute the notebook from top to bottom.
5. Make sure the computer has an internet connection because yfinance downloads data online.
6. After the final export cell runs, check the `data` folder for `AAPL_features.csv`, `MSFT_features.csv` and `TSLA_features.csv`.

## Understanding the Results
- Daily percentage returns show the percentage change from one trading day to the next.
- The 20-day and 50-day moving averages smooth short-term price movements.
- A higher standard deviation of daily returns indicates greater historical day-to-day variation over the period analysed.
- The key findings are generated from the data downloaded each time the notebook is run, so the results can change over time.

## Disclaimer
This project is for educational and data analysis purposes only. It does not provide financial advice or investment recommendations. Past stock performance does not guarantee future results.
