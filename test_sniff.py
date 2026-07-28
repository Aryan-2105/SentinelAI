from scapy.all import sniff

print("Listening for 5 packets...")
print("Open a website or YouTube in your browser.")

packets = sniff(count=5)

print(f"\nCaptured {len(packets)} packets!\n")

for packet in packets:
    print(packet.summary())