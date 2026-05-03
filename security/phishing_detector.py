import re

def detect_phishing(url):
    suspicious_keywords = ["login", "verify", "secure", "bank", "update"]
    
    score = 0

    # Rule 1: long URL
    if len(url) > 75:
        score += 1

    # Rule 2: suspicious keywords
    for word in suspicious_keywords:
        if word in url:
            score += 1

    # Rule 3: check https
    if not url.startswith("https"):
        score += 1

    # Result
    if score >= 3:
        return "PHISHING ❌"
    elif score == 2:
        return "SUSPICIOUS ⚠️"
    else:
        return "SAFE ✅"