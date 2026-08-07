import pandas as pd

# خواندن داده‌ها
df = pd.read_json("digikala_multi_page_v4_1.json")

# حذف داده‌های ناقص
df = df.dropna(subset=["price", "image"])

# تمیز کردن قیمت‌ها
df["price_clean"] = (
    df["price"]
    .str.replace("تومان", "", regex=False)
    .str.replace(",", "", regex=False)
    .str.strip()
    .astype(float)
)

# استخراج برند از عنوان
df["brand"] = df["title"].str.split().str[2]

# مرتب‌سازی
df_sorted = df.sort_values("price_clean", ascending=False)

# ذخیره خروجی‌ها
df_sorted.to_excel("digikala_report.xlsx", index=False)
df_sorted.to_csv("digikala_report.csv", index=False)

# گزارش‌ها
print("📊 تعداد محصولات:", df.shape[0])
print("📈 میانگین قیمت:", df["price_clean"].mean())
print("💰 گران‌ترین:", df["price_clean"].max())
print("🟢 ارزان‌ترین:", df["price_clean"].min())

# گزارش برندها
brand_report = df.groupby("brand")["price_clean"].mean()
brand_report.to_excel("brand_price_report.xlsx")

print("✅ گزارش‌ها ساخته شدند.")
