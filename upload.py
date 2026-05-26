import boto3
from botocore.config import Config
from pathlib import Path

ENDPOINT = "http://localhost:8333"
ACCESS_KEY = "audit-access-key"
SECRET_KEY = "audit-secret-key"
REGION = "cn-north-1"
BUCKET = "audit-files"

# 生成本地测试文件
local_file = Path("123.txt")
local_file.write_text("Hello S3! This is a test file.\n")

s3 = boto3.client(
    "s3",
    endpoint_url=ENDPOINT,
    aws_access_key_id=ACCESS_KEY,
    aws_secret_access_key=SECRET_KEY,
    region_name=REGION,
    config=Config(s3={"addressing_style": "path"}),
)

# 上传文件
s3.upload_file(str(local_file), BUCKET, "123.txt")
print(f"Uploaded {local_file} -> s3://{BUCKET}/123.txt")

# 验证
resp = s3.list_objects_v2(Bucket=BUCKET)
print("Objects in bucket:")
for obj in resp.get("Contents", []):
    print(f"  {obj['Key']} ({obj['Size']} bytes)")
