import os
import csv
import re
import requests
from bs4 import BeautifulSoup

headers = {
    "User-Agent": "Mozilla/5.0"
}

stock = input("Enter Bursa stock code: ").strip()

# Create folders
os.makedirs("data/html", exist_ok=True)
os.makedirs("data/csv", exist_ok=True)

# Download report list
url = f"https://klse.i3investor.com/web/stock/analysis-price-target/{stock}"
html = requests.get(url, headers=headers).text

report_ids = sorted(set(re.findall(r"/web/pricetarget/research/(\d+)", html)))

print(f"Found {len(report_ids)} reports.\n")

rows = []

for report_id in report_ids:

    print(f"Downloading {report_id}...")

    url = f"https://klse.i3investor.com/web/pricetarget/research/{report_id}"

    html = requests.get(url, headers=headers).text

    # Save original HTML
    with open(f"data/html/{report_id}.html", "w", encoding="utf-8") as f:
        f.write(html)

    soup = BeautifulSoup(html, "html.parser")

    title = soup.title.get_text(strip=True).replace(" | I3investor", "")

    data = {}

    cols = soup.find_all("div", class_="col")

    for i in range(len(cols)-1):

        key = cols[i].get_text(" ", strip=True).replace("\xa0", "")

        if key.endswith(":"):
            data[key[:-1]] = cols[i+1].get_text(" ", strip=True)

    report_div = soup.find("div", id="pt-research-content-div")

    if report_div:
        report_text = report_div.get_text(" ", strip=True)
        report_text = re.sub(r"\s+", " ", report_text)
    else:
        report_text = ""

    rows.append([
        report_id,
        data.get("Date",""),
        data.get("Firm",""),
        data.get("Price Target",""),
        data.get("Price Call",""),
        title,
        report_text
    ])

csv_file = f"data/csv/{stock}_reports.csv"

with open(csv_file, "w", newline="", encoding="utf-8-sig") as f:

    writer = csv.writer(f)

    writer.writerow([
        "Report ID",
        "Date",
        "Firm",
        "Target Price",
        "Call",
        "Title",
        "Report Text"
    ])

    writer.writerows(rows)

print("\nDone!")
print(f"Saved {len(rows)} reports.")
print(f"CSV : {csv_file}")
print(f"HTML: data/html/")