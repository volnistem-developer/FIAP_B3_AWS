import os
from dotenv import load_dotenv

load_dotenv()

BUCKET_NAME = os.getenv("S3_BUCKET_NAME")
S3_PREFIX = os.getenv("S3_PREFIX")

TICKERS = ["PETR4.SA", "VALE3.SA", "ITUB4.SA", "MGLU3.SA", "ABEV3.SA"]