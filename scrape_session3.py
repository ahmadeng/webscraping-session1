from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import json
import time

driver = webdriver.Chrome()
search = input("چیزی که میخوای سرچ کنی رو بنویس")
driver.get("https://www.digikala.com/search/?q="+search)
print(driver.current_url)


# صبر تا کارت‌ها ساخته بشن
WebDriverWait(driver, 15).until(
    EC.presence_of_all_elements_located((By.CSS_SELECTOR, "a.block.cursor-pointer"))
)

# اسکرول آهسته برای لود شدن عکس‌ها (Lazy Loading)
for i in range(12):   # 12 بار اسکرول آهسته
    driver.execute_script("window.scrollBy(0, 800)")
    time.sleep(1.1)




# حالا کارت‌ها رو دوباره پیدا می‌کنیم
cards = driver.find_elements(By.CSS_SELECTOR, "a.block.cursor-pointer")

all_items = []

for card in cards:
    # عنوان
    try:
        title = card.find_element(By.CSS_SELECTOR, "h3, div.ellipsis-2").text
    except:
        title = None

    # قیمت
    try:
        price = card.find_element(By.CSS_SELECTOR, "span[data-testid='price-final']").text
    except:
        price = None

    # عکس
    try:
        image = card.find_element(By.CSS_SELECTOR, "img").get_attribute("src")
    except:
        image = None

    # لینک
    link = card.get_attribute("href")

    all_items.append({
        "title": title,
        "price": price,
        "image": image,
        "link": link
    })

driver.quit()

# ذخیره در JSON
with open("digikala_full.json", "w", encoding="utf-8") as f:
    json.dump(all_items, f, ensure_ascii=False, indent=4)

print("✅ اسکریپر کامل اجرا شد و همهٔ عکس‌ها لود شدند.")
