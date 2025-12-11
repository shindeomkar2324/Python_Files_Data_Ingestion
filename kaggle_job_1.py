import boto3
import requests

# Kaggle API endpoint for a specific file
url = "https://www.kaggle.com/api/v1/datasets/download/mosapabdelghany/medical-insurance-cost-dataset/insurance.csv"

# Authenticate with Kaggle creds
auth = ("mosapabdelghany", "b84ff59e4908c96950fa11b075f5dd39")

# Stream from Kaggle → S3
s3 = boto3.client("s3")
with requests.get(url, auth=auth, stream=True) as r:
    r.raise_for_status()
    s3.upload_fileobj(r.raw, "perkin", "input/insurance.csv")

print("✅ Streamed directly from Kaggle → S3")
