from utils.aws_session import get_client
from utils.severity import finding
from utils.remediation import fix_open_ssh
from config import REGIONS


def open_security_groups():

    results = []

    for region in REGIONS:

        ec2 = get_client("ec2", region)

        try:

            groups = ec2.describe_security_groups()["SecurityGroups"]

            for sg in groups:

                for permission in sg.get("IpPermissions", []):

                    for ip_range in permission.get("IpRanges", []):

                        if ip_range.get("CidrIp") == "0.0.0.0/0":

                            port = permission.get("FromPort")

                            # SSH vulnerability
                            if port == 22:

                                results.append(
                                    finding(
                                        "EC2",
                                        f"SSH open to world in {region}: {sg['GroupId']}",
                                        "CRITICAL"
                                    )
                                )

                                # Auto remediation for SSH
                                fix_open_ssh(sg["GroupId"], region)

                            # RDP vulnerability
                            elif port == 3389:

                                results.append(
                                    finding(
                                        "EC2",
                                        f"RDP open to world in {region}: {sg['GroupId']}",
                                        "CRITICAL"
                                    )
                                )

        except Exception as e:

            print(f"Error scanning region {region}: {str(e)}")

    return results
