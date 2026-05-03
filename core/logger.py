import os
import datetime

LOG_FILE = "logs/activity.log"


def log(message, level="INFO"):
    """
    SecureJarvis logging system
    Levels: INFO, WARNING, ALERT, ERROR
    """

    if not os.path.exists("logs"):
        os.makedirs("logs")

    timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    entry = f"[{timestamp}] [{level}] {message}\n"

    with open(LOG_FILE, "a") as f:
        f.write(entry)

    print(entry.strip())