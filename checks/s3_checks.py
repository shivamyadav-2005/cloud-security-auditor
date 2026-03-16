from utils.aws_session import get_client
from utils.severity import finding
from config import REGIONS

s3 = get_client("s3", REGIONS[0])

def public_buckets():

    results = []

    buckets = s3.list_buckets()["Buckets"]

    for bucket in buckets:

        bucket_name = bucket["Name"]

        try:
            acl = s3.get_bucket_acl(Bucket=bucket_name)

            for grant in acl["Grants"]:

                if "AllUsers" in str(grant):

                    results.append(
                        finding(
                            "S3",
                            f"Public bucket detected: {bucket_name}",
                            "CRITICAL"
                        )
                    )

        except Exception:
            pass

    return results


def bucket_encryption_check():

    results = []

    buckets = s3.list_buckets()["Buckets"]

    for bucket in buckets:

        bucket_name = bucket["Name"]

        try:
            s3.get_bucket_encryption(Bucket=bucket_name)

        except Exception:

            results.append(
                finding(
                    "S3",
                    f"Encryption not enabled: {bucket_name}",
                    "HIGH"
                )
            )

    return results


def bucket_versioning_check():

    results = []

    buckets = s3.list_buckets()["Buckets"]

    for bucket in buckets:

        bucket_name = bucket["Name"]

        status = s3.get_bucket_versioning(Bucket=bucket_name)

        if status.get("Status") != "Enabled":

            results.append(
                finding(
                    "S3",
                    f"Versioning disabled: {bucket_name}",
                    "MEDIUM"
                )
            )

    return results
