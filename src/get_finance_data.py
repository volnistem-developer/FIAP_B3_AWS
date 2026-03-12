import yfinance as yf
from datetime import datetime, timedelta

def download_data(ticker):

    today = datetime.today()
    yesterday = today - timedelta(days=1)

    df = yf.download(ticker, start=yesterday.strftime("%Y-%m-%d"), end=today.strftime("%Y-%m-%d"), interval="1d")

    if df.empty:
        print(f"Nenhum dado retornado para {ticker}")
        return None

    df.reset_index(inplace=True)
    
    df.columns = [col[0] if isinstance(col, tuple) else col for col in df.columns]

    df["ticker"] = ticker

    return df