from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import json
import time
import re

driver = webdriver.Chrome()

all_items = []
seen_links = set()

def extract_image(card):
    # 1) img src
    try:
        img = card.find_element(By.CSS_SELECTOR, "img")
        src = img.get_attribute("src")
        if src and src.strip() != "":
            return src
    except:
        pass

    # 2) img data-src
    try:
        src = img.get_attribute("data-src")
        if src and src.strip() != "":
            return src
    except:
        pass

    # 3) img srcset
    try:
        srcset = img.get_attribute("srcset")
        if srcset and srcset.strip() != "":
            return srcset.split(" ")[0]
    except:
        pass

    # 4) img data-srcset
    try:
        srcset = img.get_attribute("data-srcset")
        if srcset and srcset.strip() != "":
            return srcset.split(" ")[0]
    except:
        pass

    # 5) picture > source
    try:
        source = card.find_element(By.CSS_SELECTOR, "picture source")
        src = source.get_attribute("srcset")
        if src and src.strip() != "":
            return src.split(" ")[0]
    except:
        pass

    # 6) background-image
    try:
        div = card.find_element(By.CSS_SELECTOR, "div")
        style = div.get_attribute("style")
        if "background-image" in style:
            match = re.search(r'url\("(.*?)"\)', style)
            if match:
                return match.group(1)
    except:
        pass

    return None


def extract_price(card):
    selectors = [
        "span[data-testid='price-final']",
        "span[data-testid='price-discount']",
        "span[data-testid='price-original']",
        "div[data-testid='price-info']"
    ]

    for sel in selectors:
        try:
            price = card.find_element(By.CSS_SELECTOR, sel).text
            if price and price.strip() != "":
                return price
        except:
            continue

    return None


for page in range(1, 11):
    url = f"https://www.digikala.com/search/?q=گوشی&p={page}"
    print(f"📄 در حال اسکریپ صفحه {page} ...")
    driver.get(url)

    WebDriverWait(driver, 15).until(
        EC.presence_of_all_elements_located((By.CSS_SELECTOR, "a.block.cursor-pointer"))
    )

    for i in range(15):
        driver.execute_script("window.scrollBy(0, 1000)")
        time.sleep(1.2)

    cards = driver.find_elements(By.CSS_SELECTOR, "a.block.cursor-pointer")

    for card in cards:
        link = card.get_attribute("href")

        if link in seen_links:
            continue
        seen_links.add(link)

        try:
            title = card.find_element(By.CSS_SELECTOR, "h3, div.ellipsis-2").text
        except:
            title = None

        price = extract_price(card)
        image = extract_image(card)

        all_items.append({
            "title": title,
            "price": price,
            "image": image,
            "link": link
        })

driver.quit()

with open("digikala_multi_page_v4_1.json", "w", encoding="utf-8") as f:
    json.dump(all_items, f, ensure_ascii=False, indent=4)

print("✅ نسخه 4.1 کامل شد — عکس‌ها و قیمت‌ها تقریباً بدون null")
