#!/usr/bin/env python3
"""Summarize Suricata eve.json alert events using only the Python standard library."""

import argparse
import json
from collections import Counter
from pathlib import Path


def iter_events(path):
    with path.open("r", encoding="utf-8") as handle:
        for line_number, line in enumerate(handle, start=1):
            if not line.strip():
                continue
            try:
                yield json.loads(line)
            except json.JSONDecodeError:
                print(f"[warning] Skipping invalid JSON on line {line_number}")


def main():
    parser = argparse.ArgumentParser(description="Summarize Suricata eve.json alert events.")
    parser.add_argument("eve_file", type=Path, help="Path to Suricata eve.json")
    parser.add_argument("--limit", type=int, default=20, help="Maximum alerts to display")
    args = parser.parse_args()

    if not args.eve_file.is_file():
        parser.error(f"File not found: {args.eve_file}")
    if args.limit < 1:
        parser.error("--limit must be at least 1")

    alerts = []
    for event in iter_events(args.eve_file):
        if event.get("event_type") == "alert":
            alerts.append(event)

    print(f"Suricata alert events found: {len(alerts)}")
    if not alerts:
        print("No alert events in this file.")
        return

    signatures = Counter()
    severities = Counter()
    for event in alerts:
        alert = event.get("alert", {})
        signatures[alert.get("signature", "Unknown signature")] += 1
        severities[alert.get("severity", "Unknown")] += 1

    print("\nTop signatures:")
    for signature, count in signatures.most_common():
        print(f"  {count:>4}  {signature}")

    print("\nSeverity counts:")
    for severity, count in sorted(severities.items(), key=lambda item: str(item[0])):
        print(f"  {severity}: {count}")

    print(f"\nLatest {min(args.limit, len(alerts))} alert(s):")
    for event in alerts[-args.limit:]:
        alert = event.get("alert", {})
        src = f"{event.get('src_ip', '?')}:{event.get('src_port', '?')}"
        dst = f"{event.get('dest_ip', '?')}:{event.get('dest_port', '?')}"
        print(
            f"- {event.get('timestamp', 'time unavailable')} | "
            f"{alert.get('signature', 'Unknown signature')} | "
            f"{src} -> {dst} | severity={alert.get('severity', '?')}"
        )


if __name__ == "__main__":
    main()
