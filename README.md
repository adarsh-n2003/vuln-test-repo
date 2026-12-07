# Vulnerability Remediation Sandbox

Intentionally vulnerable Python project used to test Digital Employee's `vuln_remediation` skill and GitHub PR workflow.

> **Note:** This directory is gitignored in the parent `digital-employee` repository. Do not deploy it to production.

## Quick Setup for End-to-End GitHub PR Testing

1. Initialize as a standalone git repository and push to a disposable GitHub repository:
   ```powershell
   cd vuln-test-repo
   git init
   git branch -M main
   git add .
   git commit -m "chore: initial vulnerable sandbox"
   git remote add origin https://github.com/<your-user>/vuln-remediation-sandbox.git
   git push -u origin main
   ```
   *(Note: `reports/` is listed in `.gitignore`, so your GitHub repo stays clean like a real project while keeping pre-generated reports locally in `reports/`.)*

2. Regenerate reports anytime:
   - **Bandit JSON:** `bandit -r app tests -f json -o reports/bandit_report.json`
   - **SARIF (Semgrep):** `semgrep --config=auto --sarif -o reports/scan_report.sarif`
   - **SonarQube JSON:**
     ```powershell
     sonar-scanner
     curl -u "<TOKEN>:" "http://localhost:9000/api/issues/search?componentKeys=vuln-remediation-sandbox&resolved=false&ps=500" -o reports/sonarqube_report.json
     ```
