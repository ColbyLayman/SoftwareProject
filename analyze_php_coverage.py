import json
import csv
import html
from pathlib import Path
from collections import defaultdict

RAW_DIR = Path("reports/php_coverage_raw")
REPORT_DIR = Path("reports")

coverage = defaultdict(dict)
files = sorted(RAW_DIR.glob("coverage_*.json"))

if not files:
    raise SystemExit("No coverage JSON files found.")

# Merge coverage from all HTTP requests
for json_file in files:
    with json_file.open(encoding="utf-8") as f:
        data = json.load(f)

    for filename, lines in data.items():

        if not filename.startswith("/var/www/html/catalog/"):
            continue

        if "/language/" in filename or "/view/" in filename:
            continue

        if not filename.endswith(".php"):
            continue

        filename = filename.replace("/var/www/html/", "")

        for line, status in lines.items():
            line = int(line)

            previous = coverage[filename].get(line, -2)

            coverage[filename][line] = max(previous, status)

# Calculate coverage for each observed file
results = []

for filename, lines in sorted(coverage.items()):

    executed = sum(status > 0 for status in lines.values())
    missed = sum(status == -1 for status in lines.values())

    total = executed + missed

    percentage = (executed / total * 100) if total else 0

    results.append({
        "File": filename,
        "Executable Lines": total,
        "Executed": executed,
        "Missed": missed,
        "Coverage": percentage
    })

if not results:
    raise SystemExit("No matching application coverage found.")

total_lines = sum(r["Executable Lines"] for r in results)
total_executed = sum(r["Executed"] for r in results)
total_missed = sum(r["Missed"] for r in results)

overall = (
    total_executed / total_lines * 100
    if total_lines else 0
)

# Generate CSV report
csv_path = REPORT_DIR / "php_coverage_summary.csv"

with csv_path.open("w", newline="", encoding="utf-8") as f:

    writer = csv.DictWriter(
        f,
        fieldnames=[
            "File",
            "Executable Lines",
            "Executed",
            "Missed",
            "Coverage"
        ]
    )

    writer.writeheader()

    for row in results:
        writer.writerow({
            **row,
            "Coverage": f'{row["Coverage"]:.2f}%'
        })

# Generate HTML report
html_path = REPORT_DIR / "php_coverage_report.html"

rows = ""

for r in results:

    percent = r["Coverage"]

    color = (
        "#198754" if percent >= 80
        else "#b58105" if percent >= 50
        else "#dc3545"
    )

    rows += f"""
    <tr>
        <td>{html.escape(r['File'])}</td>
        <td>{r['Executable Lines']}</td>
        <td>{r['Executed']}</td>
        <td>{r['Missed']}</td>
        <td style="color:{color}">
            {percent:.2f}%
        </td>
    </tr>
    """

report = f"""
<!DOCTYPE html>
<html>
<head>
<title>OpenCart PHP Coverage Report</title>
<style>
body {{
    font-family: Arial, sans-serif;
    margin: 40px;
    background: #f4f6f8;
}}
h1 {{ color: #16324f; }}
.summary {{
    background: white;
    padding: 20px;
    border-radius: 8px;
    margin-bottom: 25px;
}}
table {{
    width: 100%;
    border-collapse: collapse;
    background: white;
}}
th, td {{
    padding: 12px;
    border: 1px solid #ddd;
    text-align: left;
}}
th {{
    background: #16324f;
    color: white;
}}
tr:nth-child(even) {{
    background: #f2f2f2;
}}
</style>
</head>
<body>

<h1>OpenCart PHP Code Coverage Report</h1>

<div class="summary">
    <h2>Coverage Summary</h2>
    <p>HTTP Coverage Records: {len(files)}</p>
    <p>Observed PHP Files: {len(results)}</p>
    <p>Executable Lines: {total_lines}</p>
    <p>Executed Lines: {total_executed}</p>
    <p>Missed Lines: {total_missed}</p>
    <h2>Overall Observed Coverage: {overall:.2f}%</h2>
    <p>
    Scope: Observed storefront PHP files,
    excluding language and view files.
    Unloaded files and dead code are excluded.
    </p>
</div>

<table>
<tr>
    <th>PHP File</th>
    <th>Executable Lines</th>
    <th>Executed</th>
    <th>Missed</th>
    <th>Coverage</th>
</tr>

{rows}

</table>
</body>
</html>
"""

html_path.write_text(report, encoding="utf-8")

# Display terminal summary
print("\n" + "=" * 60)
print("OPENCART PHP APPLICATION COVERAGE")
print("=" * 60)

print(f"Coverage records:       {len(files)}")
print(f"Observed PHP files:     {len(results)}")
print(f"Executable lines:       {total_lines}")
print(f"Executed lines:         {total_executed}")
print(f"Missed lines:           {total_missed}")
print(f"Overall coverage:       {overall:.2f}%")

print("=" * 60)
print(f"CSV report:  {csv_path}")
print(f"HTML report: {html_path}")