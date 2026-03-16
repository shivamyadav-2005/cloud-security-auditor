import boto3

def get_client(service, region):

    return boto3.client(service, region_name=region)
