# Module 04 Hands-On Lab: Application Security & DevSecOps

## 1. Project Overview

This project demonstrates secure application development and automated security testing using Python, Flask, SQLite, and GitHub Actions.

The main objective is to prevent SQL injection through strict input validation and parameterized SQL queries, while integrating automated security checks into the CI/CD pipeline.

## 2. System Architecture

The planned application follows this workflow:

User Request → Flask API → Input Validation → Parameterized SQL Query → SQLite Database → Response

The CI/CD pipeline is designed to perform:

- Semgrep: Static Application Security Testing (SAST).
- Pytest: Automated security testing.
- Syft: Software Bill of Materials (SBOM) generation.
- Security Gate: Prevent insecure code from being merged.

## 3. Project Structure

| File | Description |
|---|---|
| app/schema.sql | Database schema and sample user records |
| app/db.py | Database connection, initialization, and input validation |
| app/app.py | Flask application and API endpoints |
| app/requirements.txt | Python dependencies |
| tests/test_sqli.py | Automated SQL injection tests |
| .github/workflows/lab-devsecops.yml | CI/CD security pipeline |

## 4. Local Setup

### Clone the repository

```bash
git clone https://github.com/hunheng-777/small-app-security.git
cd small-app-security
```

### Initialize the database

```bash
python3 -c "from app.db import init_db; init_db()"
```

### Install application dependencies

Once the Flask backend is implemented:

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r app/requirements.txt
```

### API Endpoints

The planned Flask application provides:

- `/health` — Application health check.
- `/user` — Secure user information lookup.

## 5. Security Controls

### NIST SI-10: Information Input Validation

The `sanitize_user_input()` function validates usernames using a regular expression allow-list.

Only the following inputs are permitted:

- Uppercase and lowercase English letters.
- Numbers.
- Underscores.
- Length between 3 and 30 characters.

Invalid inputs raise a ValueError before database processing.

Parameterized SQL queries will provide additional protection by separating user input from SQL instructions.

### NIST SA-11: Developer Security Testing

Semgrep is integrated into GitHub Actions to automatically scan source code for security vulnerabilities.

Automated pytest tests will verify normal and malicious input handling.

### NIST SP 800-218: Secure Software Development Framework (SSDF)

The planned Syft integration will generate a CycloneDX JSON SBOM containing software component information.

This supports software supply chain transparency and helps identify components that may be affected by known vulnerabilities.

### NIST SA-10: Developer Configuration Management

Branch protection and pull request reviews protect the main branch from unauthorized or unreviewed modifications.

## 6. Database and Input Validation Test Results

| Test | Result |
|---|---|
| Database initialization | Passed |
| Sample user retrieval | Passed |
| Valid username: tola | Accepted |
| SQL injection: ' OR 1=1 -- | Rejected |
| Invalid username: ab | Rejected |

These results verify the database helper and input validation functions. Full application security testing will be performed after backend integration.

## 7. Team Task Assignments

| Member | GitHub | Responsibility | Status |
|---|---|---|---|
| Member 1 | @Tola-Chhit | Database, input validation, documentation | Ready for review |
| Member 2 | @rothasteallar | Flask backend and parameterized queries | TODO |
| Member 3 | @hunheng-777 | Repository, branch protection, Semgrep | Complete |
| Member 4 | @farit107 | Automated SQL injection testing | TODO |
| Member 5 | @vkcadt | SBOM generation and final submission | TODO |

## 8. Expected Deliverables

- Secure Python Flask application.
- Successful CI/CD security pipeline.
- Generated CycloneDX SBOM JSON file.
- Screenshot of the successful security pipeline.
