# AWS Lambda S3 Bucket Cleanup

## Objective

Automatically delete S3 objects older than 30 days.

## Services Used

- AWS Lambda
- Amazon S3
- IAM
- CloudWatch Logs
- Boto3

## Steps

1. Created an S3 bucket.
2. Uploaded sample files.
3. Created an IAM role with least privilege.
4. Created a Python 3.12 Lambda function.
5. Used the S3 paginator to list objects.
6. Compared LastModified with the current UTC time.
7. Deleted objects older than 30 days.
8. Verified results using CloudWatch Logs.

## Testing

For testing, the threshold was temporarily set to 5 minutes and later reverted to 30 days.

## Result                                                          

Objects older than the configured threshold were successfully deleted.
