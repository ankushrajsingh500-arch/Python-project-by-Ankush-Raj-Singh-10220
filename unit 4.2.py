import csv
import json
import xml.etree.ElementTree as ET

data = [
    [1, "Rahul", "CSE", 85, "Pass"],
    [2, "Aman", "IT", 70, "Pass"],
    [3, "Riya", "CSE", 90, "Pass"],
    [4, "Priya", "IT", 45, "Fail"],
    [5, "Rohit", "CSE", 78, "Pass"],
    [6, "Neha", "IT", 88, "Pass"],
    [7, "Raj", "CSE", 60, "Pass"],
    [8, "Ankit", "IT", 55, "Pass"],
    [9, "Pooja", "CSE", 95, "Pass"],
    [10, "Amit", "IT", 40, "Fail"]
]

fields = ["ID", "Name", "Branch", "Score", "Status"]

with open("students.csv", "w", newline="") as f:
    writer = csv.writer(f)
    writer.writerow(fields)
    writer.writerows(data)

with open("students.csv", "r") as f:
    records = list(csv.DictReader(f))

scores = [int(r["Score"]) for r in records]

print("Mean:", sum(scores) / len(scores))
print("Minimum:", min(scores))
print("Maximum:", max(scores))
print("Total Records:", len(records))

clean = [r for r in records if int(r["Score"]) >= 60]

with open("students.json", "w") as f:
    json.dump(clean, f, indent=4)

root = ET.Element("Students")

for r in clean:
    student = ET.SubElement(root, "Student")
    for key, value in r.items():
        ET.SubElement(student, key).text = value

ET.ElementTree(root).write("students.xml")

html = "<html><body><h2>Student Report</h2><table border='1'>"
html += "<tr>" + "".join("<th>" + x + "</th>" for x in fields) + "</tr>"

for r in clean:
    html += "<tr>" + "".join("<td>" + r[x] + "</td>" for x in fields) + "</tr>"

html += "</table></body></html>"

with open("students.html", "w") as f:
    f.write(html)

print("JSON, XML and HTML files created!")
print("Filtered Students:", len(clean))