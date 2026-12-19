from collections import Counter
from datetime import datetime

log_data = [
    "2026-12-19 INFO Server started successfully",
    "2026-12-19 WARNING Memory usage high",
    "2026-12-19 ERROR File not found",
    "2026-12-19 INFO User logged in",
    "2026-12-19 INFO Server running",
    "2026-12-19 WARNING Slow response",
    "2026-12-19 ERROR Database failed",
    "2026-12-19 INFO User logged out",
    "2026-12-19 INFO Server started",
    "2026-12-19 WARNING Disk space low",
    "2026-12-19 ERROR Connection failed",
    "2026-12-19 INFO Backup completed",
    "2026-12-19 INFO Server running",
    "2026-12-19 WARNING CPU usage high",
    "2026-12-19 ERROR Login failed",
    "2026-12-19 INFO File uploaded",
    "2026-12-19 INFO Server started",
    "2026-12-19 WARNING Network slow",
    "2026-12-19 ERROR Server error",
    "2026-12-19 INFO Task completed"
]

with open("server.log", "w") as f:
    f.write("\n".join(log_data))

with open("server.log", "r") as f:
    lines = f.readlines()

text = "".join(lines)
words = text.split()

count = Counter()
for line in lines:
    for level in ["INFO", "WARNING", "ERROR"]:
        if level in line:
            count[level] += 1

common = Counter(words).most_common(5)

report = f"""
SERVER LOG REPORT
Total Lines: {len(lines)}
Total Words: {len(words)}
Total Characters: {len(text)}

INFO: {count['INFO']}
WARNING: {count['WARNING']}
ERROR: {count['ERROR']}

Top 5 Words:
{common}
"""

with open("report.txt", "w") as f:
    f.write(report)

with open("audit.txt", "a") as f:
    f.write("Executed: " + str(datetime.now()) + "\n")

print(report)
print("Report generated successfully!")
