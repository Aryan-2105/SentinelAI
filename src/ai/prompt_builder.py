def build_prompt(statistics, alerts):

    prompt = f"""
You are an expert Cybersecurity Analyst.

Analyze the following network traffic.

====================

Network Statistics

====================

Total Packets:
{statistics["total_packets"]}

Average Packet Size:
{statistics["average_packet_size"]}

Protocol Distribution:
{statistics["protocol_distribution"]}

Top Source IPs:
{statistics["top_source_ips"]}

Top Destination IPs:
{statistics["top_destination_ips"]}

====================

Detected Alerts

====================

{alerts}

====================

Generate the following:

1. Network Summary

2. Threat Assessment

3. Risk Level (Low / Medium / High)

4. Security Recommendations

Keep the answer under 200 words.
"""

    return prompt