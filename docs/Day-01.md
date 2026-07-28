# Day 1 - Building the First Packet Parser

## Objective

Create the first version of the Packet Parser capable of understanding both IPv4 and IPv6 packets.

---

## What I Learned

### 1. Packet Structure

A network packet consists of multiple protocol layers.

Example:

Ethernet
↓
IPv4 / IPv6
↓
TCP / UDP
↓
Application Data

Each layer has its own responsibility.

---

### 2. Important Networking Layers

- Ethernet (Data Link Layer)
- IPv4 / IPv6 (Network Layer)
- TCP / UDP (Transport Layer)
- DNS / HTTP / HTTPS (Application Layer)

---

### 3. Scapy Packet Inspection

Used Scapy to inspect captured packets.

Methods explored:

- packet.show()
- packet.layers()

Observed packets containing:

- Ethernet
- IPv4
- IPv6
- UDP
- DNS

---

### 4. Building the Packet Parser

Created the first parser class.

Responsibilities:

- Detect IPv4 packets
- Detect IPv6 packets
- Ignore unsupported packets
- Extract source address
- Extract destination address
- Identify IP version

Returned structured packet information instead of the raw Scapy packet.

Example Output:

```python
{
    "ip_version": 4,
    "src_addr": "192.168.29.240",
    "dst_addr": "192.168.29.1"
}