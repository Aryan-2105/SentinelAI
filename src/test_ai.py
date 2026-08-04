from ai.ai_summary import generate_ai_summary

statistics = {

    "total_packets": 1200,

    "average_packet_size": 432,

    "protocol_distribution": {

        "TCP": 900,

        "UDP": 250,

        "ICMP": 50

    },

    "top_source_ips": [

        ("192.168.1.100", 500),

        ("192.168.1.101", 320)

    ],

    "top_destination_ips": [

        ("8.8.8.8", 700),

        ("1.1.1.1", 200)

    ]

}

alerts = [

    {

        "type": "Port Scan",

        "source": "192.168.1.100",

        "service": "Possible Port Scan"

    },

    {

        "type": "SYN Flood",

        "source": "192.168.1.200",

        "service": "Possible SYN Flood"

    }

]

summary = generate_ai_summary(
    statistics,
    alerts
)

print(summary)