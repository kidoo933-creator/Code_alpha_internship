# CodeAlpha Cyber Security Internship Projects

**Intern:** Sai Midilesh Eddimsetty  
**Repository:** CodeAlpha Internship  
**Projects included:** 3 practical cybersecurity projects

This repository contains three independent projects prepared for the CodeAlpha Cyber Security Internship:

1. **Basic Network Sniffer** — captures and inspects packets on an interface you are authorized to monitor.
2. **Secure Coding Review** — demonstrates common web-application security weaknesses, their remediation, and a written review.
3. **Network Intrusion Detection System (NIDS)** — Suricata rules plus a Python alert summarizer.

## Repository structure

```text
Code_alpha_internship/
├── BasicNetworkSniffer/
│   ├── sniffer.py
│   ├── requirements.txt
│   └── README.md
├── SecureCodingReview/
│   ├── app_vulnerable.py
│   ├── app_secure.py
│   ├── security_review.md
│   ├── requirements.txt
│   └── README.md
└── NetworkIntrusionDetectionSystem/
    ├── local.rules
    ├── parse_alerts.py
    ├── requirements.txt
    └── README.md
```

## Quick start

Each project has its own README with installation, execution, and verification steps. Use an isolated Python virtual environment where possible.

## Responsible-use notice

Run packet capture and intrusion detection only on networks and devices you own or have explicit permission to monitor. The intentionally vulnerable web app is a local training target; bind it to localhost and never expose it to a public network. These projects are educational and are not a substitute for a production security assessment.

## Internship evidence

For a strong submission, record a short demonstration of each project, explain the implementation and results in your own words, and include screenshots of legitimate test output. Do not claim tests or deployments you have not personally performed.
