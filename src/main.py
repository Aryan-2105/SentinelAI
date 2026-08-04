from scapy.all import sniff

from parser.packet_parser import PacketParser
from analyzer.statistics import generate_statistics

packets = sniff(count=5)

parser = PacketParser()

parsed_packets = []

for packet in packets:
    result = parser.parse(packet)

    if result:
        parsed_packets.append(result)

statistics = generate_statistics(parsed_packets)

print(statistics)