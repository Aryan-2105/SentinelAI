import os
import time

from flask import Flask, render_template, request, send_file
from scapy.all import rdpcap, sniff
from detector.risk_calculator import calculate_risk

from parser.packet_parser import PacketParser
from analyzer.statistics import generate_statistics
from detector.threat_detector import detect_threats
from visualization.chart_generator import protocol_chart
from ai.ai_summary import generate_ai_summary
from exporter.csv_exporter import export_csv
from exporter.json_exporter import export_json

app = Flask(__name__)

# ==========================================================
# Paths
# ==========================================================

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

UPLOAD_FOLDER = os.path.join(BASE_DIR, "uploads")
EXPORT_FOLDER = os.path.join(BASE_DIR, "exports")

os.makedirs(UPLOAD_FOLDER, exist_ok=True)
os.makedirs(EXPORT_FOLDER, exist_ok=True)

app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER

# ==========================================================
# Store Latest Analysis (for Export)
# ==========================================================

latest_packets = []
latest_statistics = {}
latest_alerts = []
latest_ai_summary = ""

# ==========================================================
# Home
# ==========================================================

@app.route("/")
def home():
    return render_template("index.html")

# ==========================================================
# Upload PCAP
# ==========================================================

@app.route("/upload", methods=["POST"])
def upload():

    global latest_packets
    global latest_statistics
    global latest_alerts
    global latest_ai_summary

    uploaded_file = request.files["pcap_file"]

    file_path = os.path.join(
        app.config["UPLOAD_FOLDER"],
        uploaded_file.filename
    )

    uploaded_file.save(file_path)

    # Read PCAP
    packets = rdpcap(file_path)

    start_time = time.perf_counter()

    # Parse
    parser = PacketParser()

    parsed_packets = []
    successful = 0
    failed = 0

    for packet in packets:

        result = parser.parse(packet)

        if result:
            parsed_packets.append(result)
            successful += 1
        else:
            failed += 1

    success_rate = round(
        (successful / len(packets)) * 100,
        2
    ) if len(packets) > 0 else 0


    # Statistics
    statistics = generate_statistics(parsed_packets)
    print(statistics)

    # Threat Detection
    alerts = detect_threats(parsed_packets)

    #risk calculation
    risk = calculate_risk(alerts)

    # AI Summary
    try:
        ai_summary = generate_ai_summary(
            statistics,
            alerts
        )

    except Exception:

        ai_summary = (
            "AI Summary is currently unavailable."
        )

    end_time = time.perf_counter()
    analysis_time = round(
        end_time - start_time,
        3
    )
    throughput = round(
        statistics["total_packets"] / analysis_time,
        2
    ) if analysis_time > 0 else 0
    # Chart
    chart = protocol_chart(
        statistics["protocol_distribution"]
    )

    # Save Latest Analysis
    latest_packets = parsed_packets
    latest_statistics = statistics
    latest_alerts = alerts
    latest_ai_summary = ai_summary

    return render_template(
        "dashboard.html",
        statistics=statistics,
        packets=parsed_packets,
        alerts=alerts,
        chart=chart,
        ai_summary=ai_summary,
        risk=risk,
        success_rate=success_rate,
        analysis_time=analysis_time,
        throughput=throughput
    )

# ==========================================================
# Live Capture
# ==========================================================

@app.route("/live_capture", methods=["POST"])
def live_capture():

    global latest_packets
    global latest_statistics
    global latest_alerts
    global latest_ai_summary

    packets = sniff(
        timeout=10
    )

    start_time = time.perf_counter()

    parser = PacketParser()

    parsed_packets = []
    successful = 0
    failed = 0

    for packet in packets:

        result = parser.parse(packet)

        if result:
            parsed_packets.append(result)
            successful += 1
        else:
            failed += 1

    success_rate = round(
        (successful / len(packets)) * 100,
        2
    ) if len(packets) > 0 else 0    

    statistics = generate_statistics(parsed_packets)

    alerts = detect_threats(parsed_packets)

    risk = calculate_risk(alerts)

    try:

        ai_summary = generate_ai_summary(
            statistics,
            alerts
        )

    except Exception:

        ai_summary = (
            "AI Summary is currently unavailable."
        )

    end_time = time.perf_counter()
    analysis_time = round(
        end_time - start_time,
        3
    )
    throughput = round(
        statistics["total_packets"] / analysis_time,
        2
    ) if analysis_time > 0 else 0

    chart = protocol_chart(
        statistics["protocol_distribution"]
    )

    latest_packets = parsed_packets
    latest_statistics = statistics
    latest_alerts = alerts
    latest_ai_summary = ai_summary

    return render_template(
        "dashboard.html",
        statistics=statistics,
        packets=parsed_packets,
        alerts=alerts,
        chart=chart,
        ai_summary=ai_summary,
        risk=risk,
        success_rate=success_rate,
        analysis_time=analysis_time,
        throughput=throughput
    )

# ==========================================================
# Export CSV
# ==========================================================

@app.route("/export/csv")
def export_csv_route():

    filename = os.path.join(
        EXPORT_FOLDER,
        "packet_report.csv"
    )

    export_csv(
        latest_packets,
        filename
    )

    return send_file(
        filename,
        as_attachment=True
    )

# ==========================================================
# Export JSON
# ==========================================================

@app.route("/export/json")
def export_json_route():

    filename = os.path.join(
        EXPORT_FOLDER,
        "analysis_report.json"
    )

    report = {

        "statistics": latest_statistics,
        "alerts": latest_alerts,
        "ai_summary": latest_ai_summary,
        "packets": latest_packets,

    }

    export_json(
        report,
        filename
    )

    return send_file(
        filename,
        as_attachment=True
    )

# ==========================================================
# Run
# ==========================================================

if __name__ == "__main__":
    app.run(debug=True)