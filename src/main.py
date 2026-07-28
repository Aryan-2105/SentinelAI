from scapy.all import sniff

from parser.packet_parser import PacketParser

# parser = PacketParser()


# print("Starting capture...")

packets = sniff(count=5)

# print(f"\nCaptured {len(packets)} packets!")

parser = PacketParser()

for packet in packets:
    result = parser.parse(packet)
    print(result)

