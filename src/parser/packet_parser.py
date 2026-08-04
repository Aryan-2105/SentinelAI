from scapy.all import IP, IPv6
from scapy.layers.inet import TCP, UDP, ICMP


class PacketParser:
    def parse(self, packet):

        # -------------------------
        # Network Layer
        # -------------------------
        if IP in packet:
            network_layer = packet[IP]
            ip_version = 4
            ttl = network_layer.ttl

        elif IPv6 in packet:
            network_layer = packet[IPv6]
            ip_version = 6
            ttl = network_layer.hlim

        else:
            return None

        # -------------------------
        # Protocol Detection
        # -------------------------
        if packet.haslayer(TCP):
            protocol = "TCP"

        elif packet.haslayer(UDP):
            protocol = "UDP"

        elif packet.haslayer(ICMP):
            protocol = "ICMP"

        else:
            protocol = "Other"

        # -------------------------
        # Port Extraction
        # -------------------------
        src_port = None
        dst_port = None

        if packet.haslayer(TCP):
            src_port = packet[TCP].sport
            dst_port = packet[TCP].dport

        elif packet.haslayer(UDP):
            src_port = packet[UDP].sport
            dst_port = packet[UDP].dport

        # -------------------------
        # TCP Flags
        # -------------------------
        tcp_flags = None

        if packet.haslayer(TCP):
            tcp_flags = str(packet[TCP].flags)

        # -------------------------
        # Parsed Packet
        # -------------------------
        return {
            "ip_version": ip_version,

            "src_addr": network_layer.src,
            "dst_addr": network_layer.dst,

            "src_port": src_port,
            "dst_port": dst_port,

            "protocol": protocol,

            "packet_size": len(packet),

            "timestamp": packet.time,

            "ttl": ttl,

            "tcp_flags": tcp_flags,
        }