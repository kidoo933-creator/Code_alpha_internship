#!/usr/bin/env python3
"""A small, consent-based packet sniffer for authorized lab networks."""

import argparse
import sys
from datetime import datetime

try:
    from scapy.all import sniff, IP, IPv6, TCP, UDP, ICMP, ARP, Raw, wrpcap, get_if_list
except ImportError:
    print("Scapy is missing. Install dependencies with: python -m pip install -r requirements.txt")
    raise SystemExit(1)


def describe_packet(packet, show_payload=False, payload_bytes=64):
    timestamp = datetime.now().astimezone().isoformat(timespec="seconds")
    src = dst = "N/A"
    protocol = "OTHER"

    if ARP in packet:
        protocol = "ARP"
        src = packet[ARP].psrc
        dst = packet[ARP].pdst
    elif IP in packet:
        src, dst = packet[IP].src, packet[IP].dst
        if TCP in packet:
            protocol = f"TCP {packet[TCP].sport}->{packet[TCP].dport}"
        elif UDP in packet:
            protocol = f"UDP {packet[UDP].sport}->{packet[UDP].dport}"
        elif ICMP in packet:
            protocol = "ICMP"
        else:
            protocol = f"IPv4/{packet[IP].proto}"
    elif IPv6 in packet:
        src, dst = packet[IPv6].src, packet[IPv6].dst
        protocol = "IPv6"
        if TCP in packet:
            protocol = f"TCP {packet[TCP].sport}->{packet[TCP].dport}"
        elif UDP in packet:
            protocol = f"UDP {packet[UDP].sport}->{packet[UDP].dport}"

    print(f"[{timestamp}] {protocol:<18} {src} -> {dst}")

    if show_payload and Raw in packet:
        raw = bytes(packet[Raw].load)[:payload_bytes]
        printable = "".join(chr(b) if 32 <= b < 127 else "." for b in raw)
        print(f"    payload ({len(raw)} bytes max): {raw.hex(' ')}")
        print(f"    ASCII: {printable}")


def main():
    parser = argparse.ArgumentParser(
        description="Capture and summarize packets on an authorized network interface."
    )
    parser.add_argument("-i", "--interface", help="Interface name; omit to let Scapy choose")
    parser.add_argument("-c", "--count", type=int, default=0, help="Stop after N packets (0 = until Ctrl+C)")
    parser.add_argument("-t", "--timeout", type=int, help="Stop after this many seconds")
    parser.add_argument("-f", "--filter", dest="bpf_filter", help="Optional BPF filter, e.g. 'icmp' or 'tcp port 443'")
    parser.add_argument("-w", "--write", help="Optional output PCAP file")
    parser.add_argument("--payload", action="store_true", help="Show a short payload preview (may contain sensitive data)")
    parser.add_argument("--list-interfaces", action="store_true", help="List interfaces and exit")
    args = parser.parse_args()

    if args.list_interfaces:
        for item in get_if_list():
            print(item)
        return
    if args.count < 0:
        parser.error("--count must be zero or greater")
    if args.timeout is not None and args.timeout <= 0:
        parser.error("--timeout must be positive")

    print("CodeAlpha Basic Network Sniffer")
    print("Use only on networks you own or are explicitly authorized to monitor.")
    print(f"Interface: {args.interface or 'Scapy default'} | BPF: {args.bpf_filter or 'none'}")
    captured = []

    def handle(packet):
        captured.append(packet)
        describe_packet(packet, show_payload=args.payload)

    try:
        sniff(
            iface=args.interface,
            filter=args.bpf_filter,
            prn=handle,
            store=False,
            count=args.count,
            timeout=args.timeout,
        )
    except PermissionError:
        print("Permission denied. Run with the required packet-capture privileges.", file=sys.stderr)
        raise SystemExit(2)
    except OSError as exc:
        print(f"Capture error: {exc}", file=sys.stderr)
        raise SystemExit(2)
    except KeyboardInterrupt:
        print("\nCapture stopped by user.")

    print(f"\nPackets captured: {len(captured)}")
    if args.write and captured:
        wrpcap(args.write, captured)
        print(f"Saved capture to: {args.write}")


if __name__ == "__main__":
    main()
