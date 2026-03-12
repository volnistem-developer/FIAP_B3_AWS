import pandas as pd

from src.config import TICKERS

from src.get_finance_data import download_data
from src.upload_s3_data import upload_partitioned

if __name__ == "__main__":
    dfs = [download_data(t) for t in TICKERS]
    dfs = [df for df in dfs if df is not None]

    if not dfs:
        print("Nenhum dado retornado.")
    else:
        data = pd.concat(dfs)
        upload_partitioned(data)
        