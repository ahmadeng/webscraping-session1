import requests
from bs4 import BeautifulSoup
import json

url = "https://ponisha.ir/search/projects"
headers = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/123.0 Safari/537.36"
}

response = requests.get(url, headers=headers)
soup = BeautifulSoup(response.text, "html.parser")

base = "https://ponisha.ir"
titles = soup.select("span.MuiTypography-h4")

projects = []

for t in titles:
    link_parent = t.find_parent("a")
    if not link_parent:
        continue

    title = t.get_text(strip=True)
    link = base + link_parent["href"]

    # والد اصلی کارت پروژه
    card = t.find_parent("article")

    # پیدا کردن span.title داخل کارت
    title_span = card.find("span", class_="title") if card else None

    if title_span:
        # span بعدی همان قیمت است (اگر وجود داشته باشد)
        price_span = title_span.find_next("span")
        price = price_span.get_text(strip=True)
    else:
        price = "نامشخص"

    projects.append({
        "title": title,
        "link": link,
        "price": price
    })

# ذخیره در فایل JSON
with open("projects.json", "w", encoding="utf-8") as f:
    json.dump(projects, f, ensure_ascii=False, indent=4)

print("فایل projects.json ساخته شد.")
