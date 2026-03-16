from utils.aws_session import get_client

remediation_stats = {
    "ssh_fixed": 0
}

def fix_open_ssh(group_id, region):

    ec2 = get_client("ec2", region)

    try:
        ec2.revoke_security_group_ingress(
            GroupId=group_id,
            IpPermissions=[
                {
                    "IpProtocol": "tcp",
                    "FromPort": 22,
                    "ToPort": 22,
                    "IpRanges": [{"CidrIp": "0.0.0.0/0"}],
                }
            ],
        )

        remediation_stats["ssh_fixed"] += 1

    except Exception:
        pass
