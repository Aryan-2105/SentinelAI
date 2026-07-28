from scapy.all import IP, IPv6

class PacketParser:
    def parse(self, packet):

        if IP in packet:
            network_layer = packet[IP]

        elif IPv6 in packet:
            network_layer = packet[IPv6]

        else:
            return None

        return {
            "ip_version": 4 if IP in packet else 6,
            "src_addr": network_layer.src,
            "dst_addr": network_layer.dst,
        }