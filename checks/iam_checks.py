from utils.aws_session import get_client
from utils.severity import finding
from config import REGIONS

iam = get_client("iam", REGIONS[0])

def iam_users_without_mfa():

    results = []

    users = iam.list_users()["Users"]

    for user in users:

        mfa = iam.list_mfa_devices(
            UserName=user["UserName"]
        )

        if len(mfa["MFADevices"]) == 0:

            results.append(
                finding(
                    "IAM",
                    f"User without MFA: {user['UserName']}",
                    "HIGH"
                )
            )

    return results
