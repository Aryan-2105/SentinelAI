from collections import Counter

COMMON_SERVICES = {
    (80, "TCP"): "HTTP",
    (443, "TCP"): "HTTPS",
    (443, "UDP"): "QUIC (HTTP/3)",
    (53, "UDP"): "DNS",
    (53, "TCP"): "DNS",
    (21, "TCP"): "FTP",
    (22, "TCP"): "SSH",
    (23, "TCP"): "Telnet",
    (445, "TCP"): "SMB",
}
def generate_statistics(parsed_packets):
    total_packets = len(parsed_packets)

    protocol_counter = Counter()
    service_counter = Counter()
    source_counter = Counter()
    destination_counter = Counter()

    total_packet_size = 0

    for packet in parsed_packets:

        protocol_counter[packet["protocol"]] += 1

        service = COMMON_SERVICES.get(
            (packet["dst_port"], packet["protocol"])
        )

        if service:
            service_counter[service] += 1

        source_counter[packet["src_addr"]] += 1

        destination_counter[packet["dst_addr"]] += 1

        total_packet_size += packet["packet_size"]

    average_packet_size = (
        total_packet_size / total_packets
        if total_packets > 0
        else 0
    )

    return {
        "total_packets": total_packets,
        "protocol_distribution": dict(protocol_counter),
        "service_distribution": dict(service_counter),
        "top_source_ips": source_counter.most_common(5),
        "top_destination_ips": destination_counter.most_common(5),
        "average_packet_size": round(average_packet_size, 2),
}