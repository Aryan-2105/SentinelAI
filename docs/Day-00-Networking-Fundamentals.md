# Day 0 — Networking Fundamentals & Scapy

## Objective

The objective of Day 0 was to understand the fundamentals required before building SentinelAI.

Instead of directly writing a packet analyzer, the focus was on understanding how network packets are structured, how they are stored inside PCAP files, and how Python can read them using Scapy.

---

# Topics Covered

- What is a Packet?
- TCP/IP Model
- PCAP Files
- Scapy Installation
- Reading a PCAP
- Inspecting Packets
- Extracting Packet Information
- Understanding a Packet Analyzer Architecture

---

# Packet Structure

```
Ethernet
    ↓
IP
    ↓
TCP
    ↓
Application Data
```

Every packet is made up of multiple protocol layers.

Each layer provides different information that will later be used by SentinelAI.

---

# TCP/IP Model

```
Application

↓

Transport

↓

Internet

↓

Network Access
```

Responsibilities:

- Application → HTTP, HTTPS, DNS
- Transport → TCP / UDP
- Internet → IP Addressing & Routing
- Network Access → Ethernet

---

# PCAP Files

PCAP stands for **Packet Capture**.

A PCAP file is a binary recording of captured network packets.

Using PCAP files allows deterministic testing because the same packets can be analyzed repeatedly.

---

# Development Environment

Editor

- VS Code

Environment

- uv

Language

- Python 3.10

Library

- Scapy

---

# First Scapy Program

```python
from scapy.all import rdpcap

packets = rdpcap("sample_pcaps/sample.pcap")

print("Total packets:", len(packets))
```

Output

```
Total packets: 1
```

---

# Packet Inspection

```python
packets[0].show()
```

Observed Layers

- Ethernet
- IP
- TCP
- Raw

---

# Packet Summary

```python
print(packets[0].summary())
```

Output

```
Ether / IP / TCP 10.0.0.5:3267 > 207.46.134.94:http PA / Raw
```

---

# Extracting Packet Information

```python
packet = packets[0]

print(packet["IP"].src)
print(packet["IP"].dst)
print(packet["TCP"].sport)
print(packet["TCP"].dport)
```

Output

```
Source IP: 10.0.0.5
Destination IP: 207.46.134.94
Source Port: 3267
Destination Port: 80
```

---

# Reference Repository

Repository Studied

https://github.com/perryvegehan/Packet_analyzer

Key Takeaways

- Read PCAP
- Parse Packet
- Analyze Protocol
- Generate Output

---

# Skills Acquired

- Understanding packet structure
- Understanding the TCP/IP model
- Reading PCAP files
- Installing and using Scapy
- Inspecting packet layers
- Extracting IP addresses
- Extracting TCP ports
- Understanding packet analyzer architecture
