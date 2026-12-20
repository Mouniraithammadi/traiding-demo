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

## Inspect a calculation

The controls live in [app.py](app.py) and the calculations in [methods.py](methods.py). To check a moving average, use the same ticker, interval and final timestamp as the dashboard. Average the last 50 closing prices from the full series and compare the value with the latest displayed row. The five visible rows alone cannot reproduce that calculation.

---

**Topics** · [python](https://github.com/topics/python) · [streamlit](https://github.com/topics/streamlit) · [technical-analysis](https://github.com/topics/technical-analysis) · [data-visualization](https://github.com/topics/data-visualization)
