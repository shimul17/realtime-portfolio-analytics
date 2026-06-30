import asyncio
import yfinance as yf
import pandas as pd

async def fetch_stock_data(ticker: str):
    """
    Fetch historical data for a specific ticker asynchronously.
    """
    loop = asyncio.get_event_loop()
    # Since yfinance is synchronous, we run it in an executor thread pool
    df = await loop.run_in_executor(None, lambda: yf.download(ticker, period="1mo", interval="1d", progress=False))
    return ticker, df

async def get_all_portfolio_data(tickers: list):
    """
    Main function to fetch data for all tickers concurrently in parallel.
    """
    tasks = [fetch_stock_data(ticker) for ticker in tickers]
    results = await asyncio.gather(*tasks)
    return {ticker: df for ticker, df in results if not df.empty}
