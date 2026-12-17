# 🔐 Placement ZTCG Internship – Security Lab

A hands-on security engineering project focused on **repository security, secret scanning, security governance, branch protection, and deterministic SIEM log generation.**

This repository demonstrates practical security practices for maintaining a secure development environment and generating reproducible synthetic security telemetry.

---

## 📌 Project Overview

The project covers five major security areas:

1. **Repository Hygiene & Secret Protection** – Prevent accidental exposure of sensitive files and credentials.
2. **Secret Scanning** – Configure Gitleaks with default and custom detection rules.
3. **Security Governance** – Establish a vulnerability disclosure policy with defined response timelines.
4. **Branch Protection** – Enforce pull request reviews and protect the `main` branch.
5. **SIEM Log Generation** – Generate deterministic synthetic security logs for monitoring and analysis.

---

## 🛡️ 1. Repository Hygiene & Secret Scanning

Implemented repository-level security controls to prevent sensitive information from being committed or pushed.

### `.gitignore` Configuration

The `.gitignore` file blocks common sensitive files and credentials, including:

| Category | Protected Files |
|---|---|
| Environment Files | `.env`, `.env.*`, `*.env` |
| Private Keys | `*.pem`, `*.key`, `id_rsa*`, `id_ed25519*` |
| Certificates | `*.p12`, `*.pfx` |
| Credentials | `credentials.json`, `service-account*.json` |
| Secret Files | `secrets.yml`, `secrets.json`, `*secret*` |
| Cloud Configurations | `.aws/`, `.gcp/`, `.azure/`, `kubeconfig` |
| Package Tokens | `.npmrc`, `.pypirc` |

Example environment files (`.env.example`) are explicitly allowed.

### Gitleaks Configuration

Configured `.gitleaks.toml` with:

- Default Gitleaks detection rules.
- Custom environment-file secret detection.
- PEM private-key detection.
- Bearer-token detection.
- Allowlisting for example environment files and fixtures.

**Additional GitHub Security Controls:**
- GitHub Secret Protection enabled.
- GitHub Push Protection enabled.

These controls help identify exposed credentials and prevent accidental secret commits.

---

## 🔒 2. Security Governance

Created `SECURITY.md` to establish a structured vulnerability reporting and disclosure process.

### Vulnerability Response SLA

| Security Activity | Response Commitment |
|---|---|
| Acknowledgment | 3 business days |
| Initial Triage | 10 business days |
| Critical Vulnerability Fix | 30 days |
| High-Severity Vulnerability Fix | 60 days |
| Coordinated Public Disclosure | 90 days |

### Reporting Channels

Security vulnerabilities should be reported privately rather than through public GitHub issues.

Preferred reporting method:

[GitHub Security Advisories](https://github.com/bismamirza73-tech/placement-ztcg-internship/security/advisories/new)

The policy also defines:
- Supported versions.
- In-scope and out-of-scope security findings.
- Vulnerability reporting requirements.
- Coordinated disclosure procedures.
- Security researcher acknowledgment.

---

## 📊 3. Deterministic SIEM Log Generator

Developed a Python-based synthetic SIEM log generator:

**File:** `scripts/generate_siem_logs.py`

The script generates reproducible JSON Lines (JSONL) security events using a seeded pseudo-random number generator.

### Log Distribution

| Event Type | Approximate Distribution | Description |
|---|---:|---|
| Authentication Success | 70% | Normal baseline authentication activity |
| Authentication Failure | 15% | Suspicious or unsuccessful login attempts |
| IDOR Probes | 15% | Attempts to access another user's documents |

### Generated Log Fields

Each event contains structured information such as:

- Timestamp
- Event type
- Username
- Source IP address
- API endpoint
- HTTP status code
- User agent
- Request ID

Additional fields capture authentication failure reasons and IDOR probe targets.

### Generate Synthetic Logs

```bash
python scripts/generate_siem_logs.py --seed 42 --count 500 --output logs.jsonl
```

**Generator Features:**
- Seed-based reproducibility.
- Configurable event count.
- UTC timestamps.
- Structured JSONL output.
- Synthetic normal and suspicious activity.

---

## 🌿 4. GitHub Branch Protection

Configured branch protection rules for the `main` branch to enforce secure collaboration.

### Protection Rules

| Rule | Configuration |
|---|---|
| Pull Requests | Required |
| Required Approvals | 1 |
| Stale Approval Dismissal | Enabled |
| Administrator Bypass | Disabled |
| Force Pushes | Disabled |
| Branch Deletion | Disabled |

These settings help maintain code integrity and ensure changes receive review before merging.

---

## 🧪 5. Verification & Testing

The repository includes reproducible commands for validating the security configurations and log generator.

### Install Dependencies

```bash
pip install pre-commit
```

Install Gitleaks using Homebrew:

```bash
brew install gitleaks
```

Alternatively, download the appropriate binary from:

https://github.com/gitleaks/gitleaks

### Activate Pre-Commit Hooks

```bash
pre-commit install
```

*Note: This activates configured hooks when a `.pre-commit-config.yaml` file is present.*

### Scan Staged Changes

```bash
gitleaks protect --staged --verbose --redact
```

### Verify Deterministic Log Generation

Generate two log files using the same seed:

```bash
python scripts/generate_siem_logs.py --seed 42 --count 500 --output logs1.jsonl

python scripts/generate_siem_logs.py --seed 42 --count 500 --output logs2.jsonl
```

Compare the generated files:

```bash
diff logs1.jsonl logs2.jsonl
```

If the files are identical, `diff` produces no output, confirming reproducibility for the same inputs and environment.

---

## 📁 Repository Structure

```text
placement-ztcg-internship/
│
├── .gitignore
├── .gitleaks.toml
├── SECURITY.md
├── README.md
│
└── scripts/
    └── generate_siem_logs.py
```

---

## 🎯 Key Skills Demonstrated

- Git & GitHub Security
- Repository Hardening
- Secret Detection & Prevention
- Gitleaks Configuration
- Security Governance
- Vulnerability Disclosure Management
- Branch Protection Policies
- Python Scripting
- Synthetic SIEM Log Generation
- JSONL Data Handling
- Reproducible Testing

---

## 👩‍💻 Author

**Bismah Fatima**

GitHub: [@bismamirza73-tech](https://github.com/bismamirza73-tech)

Project Repository: [placement-ztcg-internship](https://github.com/bismamirza73-tech/placement-ztcg-internship)

---

*Developed as part of a practical cybersecurity and security engineering internship project.*
