import boto3
from datetime import datetime, timezone, timedelta

s3 = boto3.client("s3")

BUCKET_NAME = "my-s3-cleanup-demo-abhi2617"

# Change to timedelta(minutes=5) while testing
AGE_THRESHOLD = timedelta(days=30)


def lambda_handler(event, context):

    current_time = datetime.now(timezone.utc)

    paginator = s3.get_paginator("list_objects_v2")

    deleted_files = []

    for page in paginator.paginate(Bucket=BUCKET_NAME):

        if "Contents" not in page:
            continue

        for obj in page["Contents"]:

            object_age = current_time - obj["LastModified"]

            if object_age > AGE_THRESHOLD:

                s3.delete_object(
                    Bucket=BUCKET_NAME,
                    Key=obj["Key"]
                )

                deleted_files.append(obj["Key"])
                print(f"Deleted: {obj['Key']}")

    if deleted_files:
        return {
            "statusCode": 200,
            "body": f"Deleted {len(deleted_files)} object(s)."
        }

    return {
        "statusCode": 200,
        "body": "No objects eligible for deletion."
    }
