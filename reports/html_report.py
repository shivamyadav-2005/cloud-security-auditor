from datetime import datetime


def generate_html_report(findings, remediation_stats):

    html = f"""
    <html>
    <head>
    <title>AWS Security Report</title>

    <style>
    body {{ font-family: Arial; margin: 40px; }}

    table {{
        border-collapse: collapse;
        width: 100%;
    }}

    th, td {{
        border: 1px solid #ddd;
        padding: 10px;
    }}

    th {{
        background-color: #f4f4f4;
    }}

    .CRITICAL {{ color: red; font-weight: bold; }}
    .HIGH {{ color: orange; font-weight: bold; }}
    .MEDIUM {{ color: blue; }}
    </style>

    </head>

    <body>

    <h1>AWS Cloud Security Scan Report</h1>
    <p><b>Scan Time:</b> {datetime.now()}</p>

    <h2>Security Findings</h2>

    <table>
    <tr>
    <th>Service</th>
    <th>Issue</th>
    <th>Severity</th>
    </tr>
    """

    for f in findings:
        html += f"""
        <tr>
        <td>{f['service']}</td>
        <td>{f['issue']}</td>
        <td class="{f['severity']}">{f['severity']}</td>
        </tr>
        """

    html += f"""
    </table>

    <h2>Auto Remediation Summary</h2>

    <p><b>SSH Rules Fixed:</b> {remediation_stats['ssh_fixed']}</p>

    </body>
    </html>
    """

    with open("output/security_report.html", "w") as file:
        file.write(html)

    print("HTML report saved to output/security_report.html")
