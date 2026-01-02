import boto3
from datetime import datetime, timezone, timedelta


def get_bucket_info():
    s3_client = boto3.client('s3')

    buckets = s3_client.list_buckets()['Buckets']
    current_date = datetime.now(timezone.utc).astimezone()

    print(current_date)
    new_buckets=[]
    old_buckets=[]
    for bucket in buckets:
        bucket_name = bucket['Name']
        
        creation_date = bucket['CreationDate']
        days_ago= current_date - timedelta(days=90)

        if creation_date < days_ago:
            old_buckets.append(bucket_name)
        else:
            new_buckets.append(bucket_name)


    return{
        "total_buckets":len(buckets),
        "new_buckets":len(new_buckets),
        "old_buckets":len(old_buckets),
        "new_buckets_name":new_buckets,
        "old_buckets_name":old_buckets
    }



def get_ec2_cost_service():
    ce_client = boto3.client('ce')

    end_date = datetime.today().date()
    start_date = end_date - timedelta(days=30)

    response = ce_client.get_cost_and_usage(
        TimePeriod={
            "Start":start_date.strftime('%Y-%m-%d'),
            "End":end_date.strftime('%Y-%m-%d')
        },
        Granularity='MONTHLY',
        Metrics=['UnblendedCost'],
        Filter={
            "Dimensions":{
                "Key":"SERVICE",
                "Values":["Amazon Elastic Compute Cloud - Compute"]

            }
        }
    )

    cost = response["ResultsByTime"][0]["Total"]["UnblendedCost"]["Amount"]

    return{
        "Service":"EC2",
        "Period":"last 30 days",
        "total_cost_usd": round(float(cost),2)
    }