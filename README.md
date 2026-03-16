# 🔐 AWS Cloud Security Configuration Scanner

A Python-based tool that automatically scans AWS cloud resources to detect security misconfigurations and perform auto-remediation.

## 📌 Overview

Cloud misconfigurations are one of the leading causes of security breaches.  
This project scans AWS services and identifies insecure configurations such as:

- IAM users without MFA
- S3 bucket security issues
- EC2 security groups with open ports

The tool generates structured security reports and can automatically fix certain vulnerabilities.

---

## ⚙️ Features

- 🔎 Cloud security scanning
- 🌍 Multi-region analysis
- 👤 IAM security checks
- 📦 S3 configuration checks
- 🖥 EC2 security group analysis
- ⚠ Severity classification (Critical / High / Medium / Low)
- 🛠 Auto-remediation for insecure SSH rules
- 📊 JSON security report generation
- 🌐 HTML visual security dashboard

---

## 🧠 How It Works
AWS Account
│
▼
Python Security Scanner
│
├── IAM Checks
├── S3 Checks
└── EC2 Checks
│
▼
Security Findings
│
├── Severity Classification
├── Auto Remediation
└── Report Generation

---

## 🛠 Technologies Used

- Python
- AWS (IAM, S3, EC2)
- Boto3 (AWS SDK for Python)
- JSON
- HTML

---

## 📂 Project Structure

cloud-security-auditor
│
├── main.py
├── config.py
│
├── checks
│ ├── iam_checks.py
│ ├── s3_checks.py
│ └── ec2_checks.py
│
├── utils
│ ├── aws_session.py
│ ├── severity.py
│ └── remediation.py
│
├── reports
│ ├── json_report.py
│ └── html_report.py
│
└── output
├── security_report.json
└── security_report.html
---

## 🚀 Installation

Clone the repository:


git clone https://github.com/shivamyadav-2005/cloud-security-auditor.git

cd cloud-security-auditor


Install dependencies:


pip install boto3


---

## ▶ Usage

Run the scanner:


python3 main.py


Example output:


AWS CLOUD SECURITY CONFIG SCANNER

Security Findings:

IAM user without MFA
EC2 SSH open to world

Scan Summary

CRITICAL: 1
HIGH: 1

Auto Remediation

SSH rules fixed: 1


---

## 📊 Reports Generated

- JSON Report → `output/security_report.json`
- HTML Report → `output/security_report.html`

---

## 📈 Future Improvements

- AI-based risk prediction
- Integration with CI/CD pipelines
- Real-time cloud monitoring
- Automated remediation for more services

---

## 👨‍💻 Author

**Shivam Yadav**

Cyber Security Student

GitHub:  
https://github.com/shivamyadav-2005
