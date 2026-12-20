# Stock Indicator Dashboard

Choose AAPL, GOOGL or TSLA and a time interval from one minute to one hour. The app downloads price data and displays the five most recent rows with calculated indicators and rule-based flags.

## Run locally

From the project directory in a Python virtual environment, run

```bash
python -m pip install -r requirments.txt
python -m streamlit run app.py
```

## Read the table

Select AAPL and 15m. Compare the latest close with the 50-period moving average. The table also includes RSI, MACD difference, cumulative VWAP and ADX. Early rows may lack enough history for some indicators.

The profit target field currently has no effect on the displayed table. The flags illustrate Boolean rules for educational use.
