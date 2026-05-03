import psutil


def system_scan():
    """
    Scans running system processes like a Task Manager
    and detects suspicious behavior using rule-based risk scoring.
    """

    results = []

    for process in psutil.process_iter(['pid', 'name', 'cpu_percent', 'memory_percent']):
        try:
            name = process.info['name']
            pid = process.info['pid']
            cpu = process.info['cpu_percent'] or 0
            mem = process.info['memory_percent'] or 0

            # -----------------------------
            # 🧠 RISK ANALYSIS ENGINE
            # -----------------------------
            risk_score = 0
            reasons = []

            # 🔴 High CPU usage rule
            if cpu > 50:
                risk_score += 40
                reasons.append("High CPU usage")

            # 🔴 High memory usage rule
            if mem > 50:
                risk_score += 30
                reasons.append("High memory usage")

            # 🔴 Suspicious process name rule
            if name:
                lower_name = name.lower()
                if "unknown" in lower_name or len(lower_name) <= 3:
                    risk_score += 50
                    reasons.append("Suspicious process name")

                # 🔴 Fake/system impersonation check
                if "svchost" in lower_name and cpu > 30:
                    risk_score += 30
                    reasons.append("Abnormal svchost behavior")

            # -----------------------------
            # 📌 STORE ONLY SUSPICIOUS
            # -----------------------------
            if risk_score > 0:
                results.append({
                    "name": name,
                    "pid": pid,
                    "cpu": round(cpu, 2),
                    "memory": round(mem, 2),
                    "risk": risk_score,
                    "reasons": reasons
                })

        except (psutil.NoSuchProcess, psutil.AccessDenied, psutil.ZombieProcess):
            continue

    # Sort by highest risk first (important for security tools)
    results.sort(key=lambda x: x["risk"], reverse=True)

    return results