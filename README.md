# 🛡️ SentinelAI

> **Building an AI-Powered Deep Packet Inspection (DPI) Framework from Scratch**

[![Python](https://img.shields.io/badge/Python-3.10+-3776AB?style=for-the-badge&logo=python&logoColor=white)]()
[![Scapy](https://img.shields.io/badge/Scapy-2.7.0-green?style=for-the-badge)]()
[![uv](https://img.shields.io/badge/Package_Manager-uv-purple?style=for-the-badge)]()
[![Status](https://img.shields.io/badge/Project-Active-success?style=for-the-badge)]()
[![License](https://img.shields.io/badge/License-MIT-blue?style=for-the-badge)]()

---

## 📖 About

SentinelAI is a long-term engineering project focused on building a modern **Deep Packet Inspection (DPI)** framework from scratch using Python.

Starting with packet capture and networking fundamentals, the project gradually evolves into an AI-powered network security platform capable of protocol analysis, flow tracking, rule-based detection, traffic statistics, and intelligent threat detection.

This repository documents the complete engineering journey—from capturing the first packet to designing a scalable packet analysis framework and, eventually, an AI-assisted security system.

---

## 🎯 Project Vision

```
Live Network Traffic / PCAP
            │
            ▼
      Packet Capture
            │
            ▼
      Packet Parser
            │
            ▼
      Flow Tracking
            │
            ▼
      Rule Engine
            │
            ▼
    Statistics Engine
            │
            ▼
      Risk Analysis
            │
            ▼
    AI Threat Detection
            │
            ▼
 Interactive Dashboard
```

---

## 🚀 Current Progress

| Module | Status |
|---------|--------|
| Networking Fundamentals | ✅ Completed |
| Scapy Setup & Live Packet Capture | ✅ Completed |
| Packet Reader | ✅ Completed |
| Basic Packet Parser (IPv4 & IPv6) | ✅ Completed |
| Transport Layer Parsing (TCP/UDP) | 🚧 Next |
| Flow Tracking | ⏳ Planned |
| Rule Engine | ⏳ Planned |
| Statistics Engine | ⏳ Planned |
| Risk Analysis | ⏳ Planned |
| AI Threat Detection | ⏳ Planned |
| Interactive Dashboard | ⏳ Planned |

---

## ✨ Current Features

- ✅ Capture live network packets using Scapy
- ✅ Read and inspect packet layers
- ✅ Parse both IPv4 and IPv6 packets
- ✅ Extract source and destination IP addresses
- ✅ Detect IP version automatically
- ✅ Return structured packet information for further analysis

Example Output:

```python
{
    "ip_version": 4,
    "src_addr": "192.168.29.240",
    "dst_addr": "192.168.29.1"
}
```

---

## 📚 Learning Journal

Every development session is documented with implementation details, design decisions, and key networking concepts.

| Day | Documentation | Status |
|-----|---------------|--------|
| Day 00 | `docs/Day-00-Networking-Fundamentals.md` | ✅ |
| Day 01 | `docs/Day-01-Packet-Parser.md` | ✅ |

---

## 🛠️ Tech Stack

- Python 3.10+
- Scapy
- uv Package Manager
- VS Code
- Git & GitHub

---

## 🎯 Roadmap

- [x] Learn networking fundamentals
- [x] Capture live packets
- [x] Build the first packet parser
- [x] Support IPv4 and IPv6
- [ ] Parse TCP, UDP, and ICMP
- [ ] Extract ports and protocol information
- [ ] Build flow tracking
- [ ] Implement packet statistics
- [ ] Add rule-based detection
- [ ] Integrate AI-based threat detection
- [ ] Develop an interactive dashboard

---

> **"Don't just use networking tools. Build one."**