import logging
import boto3
import sqlite_s3_query
from botocore.exceptions import ClientError

my_aws_access_key_id = 'G12FA5J8HH4FOFLJUU41'
my_aws_secret_access_key = 'y0u8DJDnKFrKYBDPw4Oi86ulOrTcJKBaT6dLM0Tb'


s3 = boto3.client('s3',
                  endpoint_url='https://s3.twcstorage.ru',
                  aws_access_key_id=my_aws_access_key_id,
                  aws_secret_access_key=my_aws_secret_access_key,
                  region_name='ru-1')

response = s3.list_buckets()
for bucket in response['Buckets']:
    print(bucket['Name'])

