# Secure Coding Review Report

## 1. Scope and method
A small Python/Flask training application was selected for a focused manual secure-coding review. The review compares `app_vulnerable.py` with the remediated `app_secure.py`. The intentionally vulnerable sample is a local educational artifact, not a production service.

Review activities:
- Manual source inspection
- Input-flow review for query parameters
- SQL construction review
- Error and response handling review
- Verification plan for the remediated version

## 2. Findings

| ID | Severity | Area | Finding | Risk |
|---|---|---|---|---|
| SCR-01 | High | SQL construction | User-controlled category is concatenated into a SQL statement in the training example | In a database-backed implementation, crafted input could alter query logic |
| SCR-02 | Medium | Output handling | Search input is inserted directly into an HTML string | Browser may interpret attacker-controlled markup as active content (reflected XSS) |
| SCR-03 | Low | Input validation | No length or allow-list validation on query parameters | Unexpected or oversized input can reach application logic |

Severity is an educational assessment for this sample, not a formal CVSS score.

## 3. Remediation

### SCR-01 — Parameterized SQL
Use placeholders and pass values separately. The secure sample uses SQLite's `?` placeholder:
`execute("... WHERE category = ?", (category,))`.

### SCR-02 — Context-aware output encoding
Do not concatenate untrusted input into HTML. Use a template engine with autoescaping for HTML contexts. The secure sample returns JSON through Flask's JSON response handling.

### SCR-03 — Validate input
Apply length limits, format checks, and allow-lists where the business domain is finite. The secure sample validates category syntax and restricts it to known categories.

### Additional hardening
- Security response headers are added in the secure sample.
- Debug mode is disabled.
- The server binds to localhost for the training exercise.
- Database access is parameterized.

## 4. Verification plan

Start the secure application:

```bash
python app_secure.py
```

In another terminal, request a valid category:

```bash
curl "http://127.0.0.1:5002/search?category=accessories"
```

Try an unsupported category:

```bash
curl -i "http://127.0.0.1:5002/search?category=unknown"
```

Expected: valid input returns matching JSON records; unsupported input is rejected with HTTP 400. Confirm security headers with:

```bash
curl -I "http://127.0.0.1:5002/"
```

These are verification instructions. Record actual outputs after running the tests locally; do not represent planned tests as already executed.

## 5. Conclusion
The sample demonstrates how unsafe SQL construction, unsafe output handling, and missing validation can create security weaknesses. The remediated version applies parameterized queries, input allow-listing, JSON responses, security headers, and local-only execution.
