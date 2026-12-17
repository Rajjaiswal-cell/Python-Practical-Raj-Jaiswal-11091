# Name: Raj Jaiswal
# Roll Number: 11091
# Unit: 4
# Question Number: 4.2

import csv
import json
import xml.etree.ElementTree as ET
from html import escape
from statistics import mean
from pathlib import Path

OUTPUT_DIR = Path(__file__).resolve().parent

records = [
    ["ID", "Name", "Branch", "Score", "Status"],
    [1, "Aman", "CSE", 88, "Active"],
    [2, "Riya", "ECE", 76, "Active"],
    [3, "Karan", "CSE", 92, "Active"],
    [4, "Neha", "ME", 65, "Inactive"],
    [5, "Rahul", "ECE", 81, "Active"],
    [6, "Pooja", "CSE", 73, "Active"],
    [7, "Arjun", "ME", 58, "Active"],
    [8, "Simran", "ECE", 95, "Active"],
    [9, "Vikas", "CSE", 84, "Inactive"],
    [10, "Isha", "ME", 79, "Active"],
]

with open(OUTPUT_DIR / "students.csv", "w", newline="", encoding="utf-8") as file:
    writer = csv.writer(file)
    writer.writerows(records)

with open(OUTPUT_DIR / "students.csv", newline="", encoding="utf-8") as file:
    reader = csv.DictReader(file)
    data = list(reader)

for row in data:
    row["ID"] = int(row["ID"])
    row["Score"] = float(row["Score"])

threshold = 75
filtered = [row for row in data if row["Score"] >= threshold]

group_stats = {}
for branch in sorted({row["Branch"] for row in data}):
    scores = [row["Score"] for row in data if row["Branch"] == branch]
    group_stats[branch] = {
        "count": len(scores),
        "mean": round(mean(scores), 2),
        "min": min(scores),
        "max": max(scores),
    }

with open(OUTPUT_DIR / "cleaned_students.json", "w", encoding="utf-8") as file:
    json.dump({"records": filtered, "branch_summary": group_stats}, file, indent=4)

root = ET.Element("Students")
for row in filtered:
    student = ET.SubElement(root, "Student")
    for key, value in row.items():
        ET.SubElement(student, key).text = str(value)
ET.indent(root, space="  ")
ET.ElementTree(root).write(OUTPUT_DIR / "cleaned_students.xml", encoding="utf-8", xml_declaration=True)

html_rows = "\n".join(
    "<tr>" + "".join(f"<td>{escape(str(value))}</td>" for value in row.values()) + "</tr>"
    for row in filtered
)
html_content = f"""<!DOCTYPE html>
<html><head><meta charset="utf-8"><title>Student Report</title>
<style>
body {{ font-family: Arial; margin: 30px; }}
table {{ border-collapse: collapse; width: 80%; }}
th, td {{ border: 1px solid #999; padding: 8px; text-align: left; }}
th {{ background: #dce8f5; }}
tr:nth-child(even) {{ background: #f2f2f2; }}
</style></head><body>
<h1>Students scoring at least {threshold}</h1>
<table><tr><th>ID</th><th>Name</th><th>Branch</th><th>Score</th><th>Status</th></tr>
{html_rows}</table></body></html>"""

with open(OUTPUT_DIR / "student_report.html", "w", encoding="utf-8") as file:
    file.write(html_content)

print("Total records:", len(data))
print("Records meeting threshold:", len(filtered))
print("Branch summary:", json.dumps(group_stats, indent=2))
print("Created students.csv, cleaned_students.json, cleaned_students.xml and student_report.html.")
