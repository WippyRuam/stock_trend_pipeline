# stock_trend_pipeline/data_collection/stock_data.py
import yfinance as yf
import pandas as pd
from datetime import datetime, timedelta

def get_stock_data(ticker: str, days: int = 30) -> pd.DataFrame:
    """
    Fetch historical stock price data for the given ticker.
    
    :param ticker: Stock symbol (e.g., "AAPL")
    :param days: Number of past days to retrieve
    :return: DataFrame with stock OHLCV data
    """
    end_date = datetime.today()
    start_date = end_date - timedelta(days=days)
    
    df = yf.download(ticker, start=start_date, end=end_date, interval="1d")
    df.reset_index(inplace=True)
    return df

if __name__ == "__main__":
    df = get_stock_data("AAPL", days=10)
    print(df.head())
