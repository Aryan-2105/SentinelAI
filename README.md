# 🛡️ SentinelAI

> AI-Powered Network Traffic Analysis & Threat Detection System

SentinelAI is a Flask-based network traffic analysis platform that analyzes PCAP files and live network traffic to identify suspicious activities. The application parses packets using Scapy, generates protocol and service statistics, detects common network attacks, visualizes traffic through an interactive dashboard, and uses a Large Language Model (Groq LLM) to generate AI-powered security summaries.

---

## 📌 Features

- 📂 PCAP File Analysis
- 🌐 Live Network Packet Capture
- 📊 Protocol Distribution Visualization
- 🌍 Service Detection
- 🚨 Port Scan Detection
- ⚡ SYN Flood Detection
- 📡 ICMP Flood Detection
- 📈 Risk Score Calculation
- 🤖 AI-Powered Security Summary (Groq LLM)
- 📤 Export Analysis as CSV
- 📄 Export Analysis as JSON
- 📋 Interactive Packet Dashboard

---

## 🏗️ Architecture

```
                +----------------------+
                |   Upload PCAP File   |
                |   Live Capture       |
                +----------+-----------+
                           |
                           ▼
                    Packet Parser
                       (Scapy)
                           |
                           ▼
                 Parsed Packet Objects
                  /                  \
                 /                    \
                ▼                      ▼
       Statistics Engine      Threat Detector
                \                      /
                 \                    /
                  ▼                  ▼
                  Risk Calculator
                         |
                         ▼
                  AI Summary (Groq)
                         |
                         ▼
                 Interactive Dashboard
                         |
                +--------+--------+
                |                 |
                ▼                 ▼
           CSV Export       JSON Export
```

---

## 🛠️ Tech Stack

### Backend

- Python
- Flask
- Scapy

### AI

- Groq API
- Llama 3.3

### Visualization

- Plotly
- Bootstrap 5

### Data Processing

- Collections
- JSON
- CSV

---

## 📂 Project Structure

```text
SentinelAI
│
├── src
│   ├── ai
│   ├── analyzer
│   ├── detector
│   ├── exporter
│   ├── parser
│   ├── templates
│   ├── visualization
│   ├── config.py
│   └── app.py
│
├── uploads
├── exports
├── requirements.txt
├── README.md
└── .gitignore
```

---

## 🚀 Installation

Clone the repository

```bash
git clone https://github.com/YOUR_USERNAME/SentinelAI.git
```

Move into the project

```bash
cd SentinelAI
```

Create a virtual environment

```bash
python -m venv .venv
```

Activate the environment

Windows

```bash
.venv\Scripts\activate
```

Linux / macOS

```bash
source .venv/bin/activate
```

Install dependencies

```bash
pip install -r requirements.txt
```

Run the application

```bash
python src/app.py
```

---

## 📊 Dashboard Features

The dashboard provides:

- Total Packet Count
- Average Packet Size
- Protocol Distribution Chart
- Service Distribution
- Top Source IPs
- Top Destination IPs
- Threat Alerts
- Risk Score
- AI Security Summary
- Packet Details Table
- CSV Export
- JSON Export

---

## 🚨 Threat Detection

SentinelAI currently detects the following attacks:

| Threat | Description |
|---------|-------------|
| Port Scan | Detects hosts accessing many destination ports within the capture. |
| SYN Flood | Detects excessive TCP SYN packets from the same source. |
| ICMP Flood | Detects unusually high ICMP traffic from a single source. |

---

## 🤖 AI Security Summary

SentinelAI integrates the Groq LLM to generate a natural-language security report.

The AI summarizes:

- Network Overview
- Traffic Statistics
- Detected Services
- Security Threats
- Risk Assessment
- Security Recommendations

---

## 📤 Export Support

Generated reports can be exported as:

- CSV
- JSON

These reports can be used for documentation or further analysis.

---

## 📸 Screenshots

### Home Page

> *(Add screenshot here)*

### Dashboard

> *(Add screenshot here)*

### Threat Detection

> *(Add screenshot here)*

### AI Summary

> *(Add screenshot here)*

---

## 🔮 Future Improvements

- Real-time dashboard updates using WebSockets
- Machine Learning based anomaly detection
- User authentication
- Multi-user support
- PDF report generation
- Threat intelligence integration
- Docker deployment

---

## 👨‍💻 Author

**Aryan Roy**

B.Tech – Artificial Intelligence & Machine Learning

---

## ⭐ Support

If you found this project useful, consider giving it a ⭐ on GitHub.