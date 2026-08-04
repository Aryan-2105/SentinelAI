from collections import defaultdict

from config import (
    PORT_SCAN_THRESHOLD,
    SYN_FLOOD_THRESHOLD,
    ICMP_FLOOD_THRESHOLD,
)
def detect_threats(parsed_packets):

    alerts = []

    # Data Structures
    visited_ports = defaultdict(set)
    syn_counts = defaultdict(int)
    icmp_counts = defaultdict(int)

    # ==========================
    # First Pass : Collect Data
    # ==========================
    for packet in parsed_packets:

        src_ip = packet["src_addr"]
        dst_port = packet["dst_port"]

        # -------------------------
        # Port Scan Data
        # -------------------------
        if dst_port is not None:
            visited_ports[src_ip].add(dst_port)

        # -------------------------
        # SYN Count
        # -------------------------
        if packet["tcp_flags"] == "S":
            syn_counts[src_ip] += 1

        # -------------------------
        # ICMP Count
        # -------------------------
        if packet["protocol"] == "ICMP":
            icmp_counts[src_ip] += 1

    # ==========================
    # Second Pass : Port Scan
    # ==========================
    for source_ip, ports in visited_ports.items():

        if len(ports) >= PORT_SCAN_THRESHOLD:

            alerts.append({
                "type": "Port Scan",
                "source": source_ip,
                "ports_scanned": len(ports),
                "ports": sorted(list(ports))
            })

    # ==========================
    # Third Pass : SYN Flood
    # ==========================
    for source_ip, syn_count in syn_counts.items():

        if syn_count >= SYN_FLOOD_THRESHOLD:

            alerts.append({
                "type": "SYN Flood",
                "source": source_ip,
                "syn_packets": syn_count
            })

    # ==========================
    # Fourth Pass : ICMP Flood
    # ==========================
    for source_ip, icmp_count in icmp_counts.items():

        if icmp_count >= ICMP_FLOOD_THRESHOLD:

            alerts.append({
                "type": "ICMP Flood",
                "source": source_ip,
                "icmp_packets": icmp_count
            })

    return alerts