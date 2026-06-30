import pandas as pd
import numpy as np

def calculate_portfolio_metrics(df_dict: dict):
    """
    Calculate annualized returns and volatility/risk for each asset in the portfolio.
    """
    metrics = {}
    for ticker, df in df_dict.items():
        # Calculate daily returns based on 'Close' price
        close_col = df['Close'].squeeze()
        daily_returns = close_col.pct_change().dropna()
        
        # Advanced financial calculations (Annualized Return & Volatility)
        avg_daily_return = daily_returns.mean()
        annual_return = avg_daily_return * 252
        annual_volatility = daily_returns.std() * np.sqrt(252)
        
        metrics[ticker] = {
            "Annual Return (%)": round(annual_return * 100, 2),
            "Volatility/Risk (%)": round(annual_volatility * 100, 2)
        }
    return pd.DataFrame(metrics).T
