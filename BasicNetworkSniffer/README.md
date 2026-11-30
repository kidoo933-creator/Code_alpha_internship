# Project 1 — Basic Network Sniffer

## Objective
Capture packets on an authorized network interface and summarize packet metadata: timestamp, source, destination, protocol, and (optionally) a short payload preview. Captures can be saved as PCAP for later analysis.

## Features
- Interface listing and selection
- Optional packet count and time limit
- BPF capture filters such as `icmp` or `tcp port 443`
- IPv4, IPv6, ARP, TCP, UDP, and ICMP identification
- Optional, length-limited payload preview
- Optional PCAP output

## Requirements
- Python 3.9+
- Scapy
- Npcap on Windows, or libpcap-compatible capture support on Linux
- Packet-capture privileges on the selected machine

## Installation

```bash
python -m venv .venv
# Windows:
.venv\Scripts\activate
# Linux/macOS:
source .venv/bin/activate
python -m pip install -r requirements.txt
```

On Windows, install Npcap from its official project website if Scapy cannot access interfaces. On Linux, run with the minimum privileges required for packet capture.

## Usage

List interfaces:

```bash
python sniffer.py --list-interfaces
```

Capture 20 ICMP packets:

```bash
python sniffer.py --interface "YOUR_INTERFACE" --filter icmp --count 20
```

Capture for 30 seconds and save a PCAP:

```bash
python sniffer.py --interface "YOUR_INTERFACE" --timeout 30 --write lab_capture.pcap
```

Show a short payload preview (use only in a controlled lab):

```bash
python sniffer.py --interface "YOUR_INTERFACE" --filter "tcp" --count 10 --payload
```

Replace the interface placeholder with a name shown by `--list-interfaces`.

## Expected output
Each packet is printed as a timestamp, protocol, source, and destination. TCP/UDP output also includes source and destination ports. The final summary reports the number of captured packets and the PCAP path if saved.

## Limitations
- Capture visibility depends on interface, operating system, permissions, network topology, and switched-network behavior.
- Encrypted application data remains encrypted; this tool does not decrypt TLS.
- Payload previews can expose private information. They are disabled by default and deliberately limited.

## Ethics
Capture only traffic you own or have explicit permission to inspect. Do not use this tool to collect other people's credentials or private communications.
