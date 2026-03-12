import boto3
from io import BytesIO

from src.config import S3_PREFIX, BUCKET_NAME

def upload_partitioned(df):

    s3 = boto3.client("s3")

    for (ticker, date), df_group in df.groupby([df["ticker"], df["Date"].dt.date]):
        year = date.year
        month = f"{date.month:02d}"
        day = f"{date.day:02d}"

        buffer = BytesIO()
        df_group.to_parquet(buffer, index=False)

        s3_key = (
            f"{S3_PREFIX}/"
            f"ticker={ticker}/"
            f"year={year}/"
            f"month={month}/"
            f"day={day}/"
            f"dados.parquet"
        )

        s3.put_object(
            Bucket=BUCKET_NAME,
            Key=s3_key,
            Body=buffer.getvalue()
        )

        print(f"Enviado: {s3_key}")