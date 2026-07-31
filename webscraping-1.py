import requests
from bs4 import BeautifulSoup

url = "https://ponisha.ir/search/projects"   # یا هر صفحه‌ای که تست می‌کنی
response = requests.get(url)
soup = BeautifulSoup(response.text, "html.parser")

# پیدا کردن همه spanهایی که کلاس h4 دارند
titles = soup.find_all("span", class_="MuiTypography-h4")

for t in titles:
    print(t.text.strip())
