# Name: Raj Jaiswal
# Roll Number: 11091
# Unit: 4
# Question Number: 4.1

from collections import Counter
from datetime import datetime
from pathlib import Path
import re

OUTPUT_DIR = Path(__file__).resolve().parent

log_lines = [
    "2026-12-01 09:00:00 INFO Server started successfully",
    "2026-12-01 09:02:00 INFO User login successful",
    "2026-12-01 09:04:00 WARNING High memory usage detected",
    "2026-12-01 09:06:00 INFO Database connection established",
    "2026-12-01 09:08:00 ERROR Database connection failed",
    "2026-12-01 09:10:00 INFO Retry connection started",
    "2026-12-01 09:12:00 INFO User logout successful",
    "2026-12-01 09:14:00 WARNING Disk space is low",
    "2026-12-01 09:16:00 INFO Backup started",
    "2026-12-01 09:18:00 INFO Backup completed",
    "2026-12-01 09:20:00 ERROR File not found",
    "2026-12-01 09:22:00 INFO Request received",
    "2026-12-01 09:24:00 INFO Request processed",
    "2026-12-01 09:26:00 WARNING Slow response detected",
    "2026-12-01 09:28:00 INFO Cache refreshed",
    "2026-12-01 09:30:00 ERROR Service unavailable",
    "2026-12-01 09:32:00 INFO Service restarted",
    "2026-12-01 09:34:00 INFO User login successful",
    "2026-12-01 09:36:00 WARNING CPU usage high",
    "2026-12-01 09:38:00 INFO Server running normally",
]

with open(OUTPUT_DIR / "server.log", "w", encoding="utf-8") as file:
    file.write("\n".join(log_lines) + "\n")

with open(OUTPUT_DIR / "server.log", "r", encoding="utf-8") as file:
    content = file.read()

lines = content.splitlines()
words = re.findall(r"\b[\w']+\b", content.lower())
severity_counts = {level: sum(level in line for line in lines)
                   for level in ("INFO", "WARNING", "ERROR")}
top_words = Counter(words).most_common(5)

report = [
    "SERVER LOG ANALYSIS REPORT",
    "=" * 30,
    f"Total lines: {len(lines)}",
    f"Total words: {len(words)}",
    f"Total characters: {len(content)}",
    "",
    "Severity counts:",
]
report.extend(f"{level}: {count}" for level, count in severity_counts.items())
report.append("")
report.append("Top 5 frequent words:")
report.extend(f"{word}: {count}" for word, count in top_words)

with open(OUTPUT_DIR / "report.txt", "w", encoding="utf-8") as file:
    file.write("\n".join(report))

with open(OUTPUT_DIR / "audit.txt", "a", encoding="utf-8") as file:
    file.write(f"Executed at: {datetime.now().isoformat(timespec='seconds')}\n")

print("\n".join(report))
print("\nCreated server.log, report.txt and updated audit.txt.")
