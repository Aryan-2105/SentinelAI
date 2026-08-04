from detector.threat_detector import detect_threats

parsed_packets = []

# -------------------------
# Port Scan Test
# -------------------------
for port in [21, 22, 23, 25, 53, 80, 110, 139, 443, 445, 3389]:

    parsed_packets.append({
        "src_addr": "192.168.1.100",
        "dst_addr": "10.0.0.1",
        "src_port": 50000,
        "dst_port": port,
        "protocol": "TCP",
        "packet_size": 100,
        "timestamp": 0,
        "ttl": 64,
        "tcp_flags": "S"
    })

# -------------------------
# SYN Flood Test
# -------------------------
for _ in range(60):

    parsed_packets.append({
        "src_addr": "192.168.1.200",
        "dst_addr": "10.0.0.2",
        "src_port": 45000,
        "dst_port": 80,
        "protocol": "TCP",
        "packet_size": 100,
        "timestamp": 0,
        "ttl": 64,
        "tcp_flags": "S"
    })

# -------------------------
# ICMP Flood Test
# -------------------------
for _ in range(70):

    parsed_packets.append({
        "src_addr": "192.168.1.150",
        "dst_addr": "8.8.8.8",
        "src_port": None,
        "dst_port": None,
        "protocol": "ICMP",
        "packet_size": 64,
        "timestamp": 0,
        "ttl": 64,
        "tcp_flags": None
    })

alerts = detect_threats(parsed_packets)

for alert in alerts:
    print(alert)