import pandas as pd
from pathlib import Path
import sys
import boto3



def main():
    # Compute path to sample_files/users.parquet relative to repository root.
    # This makes the script work regardless of current working directory.
    script_dir = Path(__file__).resolve().parents[1]
    parquet_path = script_dir / "sample_files" / "transactions.parquet"

    if not parquet_path.exists():
        print(f"Error: parquet file not found at {parquet_path}")
        #print("Looked relative to the repository root (two levels up from this script).")
        sys.exit(2)

    df = pd.read_parquet(parquet_path, engine="pyarrow")
    print(df.head())

    #Upload to s3 bucket
    s3_client = boto3.client("s3")
    bucket_name = "Test_bucket"
    local_file_path = parquet_path
    object_name = "transactions.parquet"
    object_key = f"sample_files/{object_name}"
    
    try:
        s3_client.upload_file(local_file_path, bucket_name, object_key)
    except Exception as e:
        print(f"Error uploading file: {e}")
        sys.exit(3)

    sns_client = boto3.client('sns', region_name='YOUR_AWS_REGION')

    topic_arn = 'arn:aws:sns:REGION:ACCOUNT_ID:TOPIC_NAME'
    message_body = 'This is my message.'
    subject = 'Important Notification'

    response = sns_client.publish(
        TopicArn=topic_arn,
        Message=message_body,
        Subject=subject
    )


if __name__ == "__main__":
    main()