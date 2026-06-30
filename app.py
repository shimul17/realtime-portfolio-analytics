import streamlit as st
import asyncio
import plotly.graph_objects as go
from src.data_fetcher import get_all_portfolio_data
from src.analytics import calculate_portfolio_metrics

st.set_page_config(page_title="Global Portfolio Analytics", layout="wide")
st.title("📈 Real-Time Multi-Asset Portfolio Analytics Dashboard")

# Sidebar for user inputs
st.sidebar.header("Portfolio Settings")
tickers_input = st.sidebar.text_input("Enter Tickers (Comma separated)", "AAPL, MSFT, BTC-USD, GOOGL")
tickers = [t.strip() for t in tickers_input.split(",")]

if st.sidebar.button("Analyze Portfolio"):
    with st.spinner("Fetching market data asynchronously..."):
        # Running the async function
        data = asyncio.run(get_all_portfolio_data(tickers))
        
    if data:
        st.success("Data successfully loaded!")
        
        # Displaying the Performance Metrics Table
        st.subheader("📊 Portfolio Performance & Risk Metrics")
        metrics_df = calculate_portfolio_metrics(data)
        st.dataframe(metrics_df, use_container_width=True)
        
        # Displaying the Historical Trend Chart
        st.subheader("📉 Historical Closing Price Trends")
        fig = go.Figure()
        for ticker, df in data.items():
            fig.add_trace(go.Scatter(x=df.index, y=df['Close'].squeeze(), name=ticker, mode='lines'))
        
        fig.update_layout(template="plotly_dark", xaxis_title="Date", yaxis_title="Price (USD)")
        st.plotly_chart(fig, use_container_width=True)
    else:
        st.error("No data found. Please check the tickers again.")
