from scapy.all import rdpcap

packets = rdpcap("sample_pcaps/sample.pcap")

for packet in packets:
    print("---------------------")
    print("Source IP      :", packet["IP"].src)
    print("Destination IP :", packet["IP"].dst)
    print("Source Port    :", packet["TCP"].sport)
    print("Destination Port:", packet["TCP"].dport)