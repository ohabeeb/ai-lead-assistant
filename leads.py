import csv
from datetime import datetime
from pathlib import Path

FILE = Path("leads.csv")

def save_lead(message, result):
    is_new = not FILE.exists()
    with open(FILE, "a", newline="", encoding="utf-8-sig") as f:
        writer = csv.writer(f)
        if is_new:
            writer.writerow(["time", "message", "score", "reason"])
        writer.writerow([
            datetime.now().strftime("%Y-%m-%d %H:%M"),
            message,
            result["score"],
            result["reason"],
        ])