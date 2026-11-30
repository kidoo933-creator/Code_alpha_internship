# Project 2 — Secure Coding Review

## Objective
Review a small Python web application, identify security weaknesses, explain their impact, and provide a remediated implementation.

## Project files
- `app_vulnerable.py` — intentionally insecure local training sample.
- `app_secure.py` — corrected implementation.
- `security_review.md` — findings, risk, remediation, and verification plan.

## Findings covered
1. Unsafe SQL string construction (SQL injection risk).
2. Unescaped user input inserted into HTML (reflected XSS risk).
3. Missing input validation and length limits.

## Requirements
- Python 3.9+
- Flask

## Installation

```bash
python -m venv .venv
# Activate the environment, then:
python -m pip install -r requirements.txt
```

## Run the vulnerable sample — local lab only

```bash
python app_vulnerable.py
```

Open only on the same machine at `http://127.0.0.1:5001/`. Example review inputs:
- `/?q=hello`
- `/search?category=accessories`

The vulnerable SQL example is simulated and does not connect to a database. This is intentional: the report explains the unsafe construction without providing a live database target.

Stop with Ctrl+C.

## Run the remediated app

```bash
python app_secure.py
```

Test valid and invalid inputs using the commands in `security_review.md`. The secure app uses a local SQLite database created automatically.

## Safety
Never deploy the vulnerable sample, expose it to a LAN/public interface, or enter real credentials or personal data. Both apps bind to localhost. Keep the vulnerable version strictly inside a controlled training environment.
