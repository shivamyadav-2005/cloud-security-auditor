from checks.iam_checks import iam_users_without_mfa
from checks.s3_checks import public_buckets, bucket_encryption_check, bucket_versioning_check
from checks.ec2_checks import open_security_groups

from reports.json_report import generate_json_report
from reports.html_report import generate_html_report

from utils.remediation import remediation_stats


class Colors:
    RED = '\033[91m'
    YELLOW = '\033[93m'
    BLUE = '\033[94m'
    END = '\033[0m'


def print_summary(findings):

    summary = {
        "CRITICAL": 0,
        "HIGH": 0,
        "MEDIUM": 0,
        "LOW": 0
    }

    for f in findings:
        severity = f["severity"]

        if severity in summary:
            summary[severity] += 1

    print("\nScan Summary")
    print("------------")

    for level, count in summary.items():
        print(f"{level}: {count}")


def print_remediation_summary():

    print("\nAuto Remediation")
    print("----------------")
    print(f"SSH rules fixed: {remediation_stats['ssh_fixed']}")


def run_scan():

    print("""
=====================================
 AWS CLOUD SECURITY CONFIG SCANNER
=====================================
""")

    print("Scanning AWS services...\n")

    findings = []

    findings += iam_users_without_mfa()
    findings += public_buckets()
    findings += bucket_encryption_check()
    findings += bucket_versioning_check()
    findings += open_security_groups()

    if not findings:
        print("No security issues found.")
    else:
        print("Security Findings:\n")

        for f in findings:

            severity = f["severity"]

            if severity == "CRITICAL":
                print(Colors.RED + str(f) + Colors.END)

            elif severity == "HIGH":
                print(Colors.YELLOW + str(f) + Colors.END)

            else:
                print(Colors.BLUE + str(f) + Colors.END)

    print(f"\nTotal Findings: {len(findings)}")

    print_summary(findings)
    print_remediation_summary()

    generate_json_report(findings, remediation_stats)
    generate_html_report(findings, remediation_stats)

    print("\nScan completed successfully.")


if __name__ == "__main__":
    run_scan()
