# stock_trend_pipeline/data_collection/news_data.py
import requests
import pandas as pd
from datetime import datetime, timedelta
import os
from dotenv import load_dotenv

load_dotenv() 

NEWSAPI_KEY = os.getenv("NEWSAPI_KEY")

def get_financial_news(query: str, days: int = 3) -> pd.DataFrame:
    """
    Fetch recent news articles for the given query using NewsAPI.
    
    :param query: Keyword or company name
    :param days: Number of past days to retrieve
    :return: DataFrame with news articles
    """
    if not NEWSAPI_KEY:
        raise ValueError("NEWSAPI_KEY not found. Please set it in your .env file.")

    end_date = datetime.now()
    start_date = end_date - timedelta(days=days)

    url = "https://newsapi.org/v2/everything"
    params = {
        "q": query,
        "from": start_date.strftime("%Y-%m-%d"),
        "to": end_date.strftime("%Y-%m-%d"),
        "language": "en",
        "sortBy": "publishedAt",
        "apiKey": NEWSAPI_KEY,
        "pageSize": 50
    }

    response = requests.get(url, params=params)
    data = response.json()

    if "articles" not in data:
        raise ValueError(f"Error fetching news: {data}")

    df = pd.DataFrame(data["articles"])
    return df[["source", "author", "title", "description", "url", "publishedAt"]]

if __name__ == "__main__":
    news_df = get_financial_news("Apple", days=3)
    print(news_df.head())
