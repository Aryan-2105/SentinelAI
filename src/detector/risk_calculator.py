def calculate_risk(alerts):

    score = 0

    for alert in alerts:

        if alert["type"] == "Port Scan":
            score += 40

        elif alert["type"] == "SYN Flood":
            score += 35

        elif alert["type"] == "ICMP Flood":
            score += 25

    score = min(score, 100)

    if score >= 70:
        level = "High"

    elif score >= 40:
        level = "Medium"

    else:
        level = "Low"

    return {
        "score": score,
        "level": level
    }