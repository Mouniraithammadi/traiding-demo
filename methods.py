import yfinance as yf
import pandas as pd
import ta

def get_stock_data(ticker, interval):
    return yf.download(ticker, interval=interval)


def calculate_indicators(df):
    df['RSI'] = ta.momentum.RSIIndicator(df['Close']).rsi()
    df['MACD'] = ta.trend.MACD(df['Close']).macd_diff()
    df['MA'] = ta.trend.SMAIndicator(df['Close'], window=50).sma_indicator()
    df['VWAP'] = (df['Volume'] * df['Close']).cumsum() / df['Volume'].cumsum()
    df['ADX'] = ta.trend.ADXIndicator(df['High'], df['Low'], df['Close']).adx()
    return df
def generate_signals(df):
    df['Buy_Signal'] = (
        (df['RSI'] > 60) |
        (df['MACD'] > 0) |
        (df['Close'] > df['MA']) |
        (df['Close'] > df['VWAP'])
    ).astype(int)
    
    df['Sell_Signal'] = (
        (df['RSI'] < 40) |
        (df['MACD'] < 0) |
        (df['Close'] < df['MA']) |
        (df['Close'] < df['VWAP'])
    ).astype(int)
    
    return df
def simulate_trades(df, initial_balance=10000, quantity=10):
    balance = initial_balance
    stocks = 0
    for i in range(1, len(df)):
        if df['Buy_Signal'].iloc[i] and balance >= df['Close'].iloc[i] * quantity:
            balance -= df['Close'].iloc[i] * quantity
            stocks += quantity
            print(f"Buy: {quantity} at {df['Close'].iloc[i]}")
        
        if df['Sell_Signal'].iloc[i] and stocks >= quantity:
            balance += df['Close'].iloc[i] * quantity
            stocks -= quantity
            print(f"Sell: {quantity} at {df['Close'].iloc[i]}")

    return balance
def check_profit_target(df, profit_target):
    df['Profit_Target_Reached'] = (df['Close'] >= profit_target).astype(int)
    return df

def apply_custom_conditions(df, custom_condition_func):
    return custom_condition_func(df)
