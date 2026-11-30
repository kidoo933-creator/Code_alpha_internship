# Project 3 — Network Intrusion Detection System (Suricata)

## Objective
Use Suricata to inspect network traffic, match local detection rules, and generate alert events. A Python utility summarizes alert records from Suricata's EVE JSON log.

## Features
- Custom alert-only Suricata signatures
- ICMP echo request visibility
- HTTP administrative-path and traversal-pattern indicators
- Threshold-based TCP SYN burst alert
- EVE JSON alert summary by signature and severity
- No automatic blocking or disruptive response

## Requirements
- Suricata 6+ or a compatible current release
- Python 3.9+ (alert parser uses only the standard library)
- Administrator/root privileges may be required to capture traffic

## 1. Install Suricata
Install Suricata using the official instructions for your operating system: https://suricata.io/download/

Confirm installation:

```bash
suricata --build-info
```

## 2. Add the custom rules
Copy `local.rules` into the Suricata rules directory. In `suricata.yaml`, ensure the rules file is listed under `rule-files`, for example:

```yaml
rule-files:
  - suricata.rules
  - local.rules
```

Ensure `HOME_NET` is set to the correct local lab subnet and EVE JSON logging is enabled. The exact configuration path varies by operating system.

Validate the configuration:

```bash
suricata -T -c /etc/suricata/suricata.yaml
```

Use the actual configuration path on your system.

## 3. Monitor an authorized interface
For a Linux lab interface (replace `eth0` with the correct interface):

```bash
sudo suricata -c /etc/suricata/suricata.yaml -i eth0
```

For a PCAP file from your own lab:

```bash
suricata -r lab_capture.pcap -c /etc/suricata/suricata.yaml
```

Suricata commonly writes EVE JSON to `/var/log/suricata/eve.json`; check your configuration for the actual path.

## 4. Generate benign test events
From a device you own on the monitored lab network:
- Send a normal ICMP ping to a lab host to test the ICMP alert.
- If you operate a local HTTP test server, request a harmless path such as `/admin` to test the URI rule.

Do not scan or probe networks without explicit authorization. The rules are alert-only and are intended for controlled testing.

## 5. Summarize alerts

```bash
python parse_alerts.py /var/log/suricata/eve.json
```

Show up to 50 recent alert events:

```bash
python parse_alerts.py /path/to/eve.json --limit 50
```

## Detection notes and limitations
- Rules are starter examples, not a complete enterprise detection policy.
- HTTP URI inspection requires traffic Suricata can parse as HTTP; encrypted HTTPS paths are not visible without an authorized TLS inspection arrangement.
- A SYN threshold may need tuning for the traffic volume of the lab.
- Alert-only rules do not block traffic or automatically isolate hosts.
- Detection quality depends on correct interface selection, HOME_NET, rule loading, and logging configuration.

## Evidence to capture
For your internship demonstration, show the Suricata version, successful configuration test, rule file, a benign lab-generated alert, and the parser output. Only claim results you actually observed.
