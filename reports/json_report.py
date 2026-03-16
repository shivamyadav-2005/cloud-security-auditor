import json
from datetime import datetime


def generate_json_report(findings, remediation_stats):

    report = {
        "scan_time": str(datetime.now()),
        "total_findings": len(findings),
        "remediation_summary": remediation_stats,
        "findings": findings
    }

    with open("output/security_report.json", "w") as file:
        json.dump(report, file, indent=4)

    print("Report saved to output/security_report.json")
