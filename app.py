import streamlit as st
from methods import *
st.title('Stock Market Analysis Tool')

ticker = st.selectbox('Select Stock', ['AAPL', 'GOOGL', 'TSLA'])
interval = st.selectbox('Select Timeframe', ['1m', '5m', '15m', '30m' , '60m'])
profit_target = st.number_input('Profit Target', min_value=0.0, step=0.1)

df = get_stock_data(ticker, interval)
df = calculate_indicators(df)
df = generate_signals(df)

st.write(df.tail())
