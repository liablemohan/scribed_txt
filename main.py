import time
import csv
import re
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager

# ==================================================
# CONFIGURATION
# ==================================================
URL = "https://www.scribd.com/document/750771380/Rao-K-Ramakrishna-Editor-Paranjpe-Anand-Editor-Dalal-Ajit-K-Editor-Handbook-of-Indian-Psychology-Foundation-Books-2011"


TOTAL_PAGES = 625
HUMAN_DELAY = 20

CSV_FILE = "scribd_page_urls.csv"

# Regex to extract page number from URL
PAGE_REGEX = r'/images/(\\d+)-[a-f0-9]+\\.jpg'

# ==================================================
# DRIVER SETUP
# ==================================================
options = Options()
options.add_argument("--disable-blink-features=AutomationControlled")
options.add_argument("--start-maximized")

driver = webdriver.Chrome(
    service=Service(ChromeDriverManager().install()),
    options=options
)

driver.get(URL)
print("⏳ Waiting for page load / manual login...")
time.sleep(20)

# ==================================================
# STORAGE
# ==================================================
page_map = {}  # page_number -> url

# ==================================================
# JS EXTRACTION (NO DOM BLOCKING)
# ==================================================
JS_EXTRACT = """
let imgs = document.querySelectorAll('img.absimg');
let urls = [];

imgs.forEach(img => {
    if (img.src && img.src.includes('/images/')) {
        urls.push(img.src);
    }
});

return urls;
"""

# ==================================================
# SCROLL + EXTRACT LOOP
# ==================================================
for step in range(1, TOTAL_PAGES + 1):
    print(f"📜 Scrolling step {step}/{TOTAL_PAGES}")

    driver.execute_script(
        f"window.scrollTo(0, document.body.scrollHeight * {step / TOTAL_PAGES});"
    )

    time.sleep(HUMAN_DELAY)

    try:
        urls = driver.execute_script(JS_EXTRACT)

        for url in urls:
            match = re.search(PAGE_REGEX, url)
            if match:
                page = int(match.group(1))

                # store only first occurrence (avoid duplicates)
                if page not in page_map:
                    page_map[page] = url

    except Exception:
        print("⚠️ Browser busy, continuing...")

driver.quit()

# ==================================================
# SAVE CSV
# ==================================================
with open(CSV_FILE, "w", newline="", encoding="utf-8") as f:
    writer = csv.writer(f)
    writer.writerow(["page_number", "image_url"])

    for page in sorted(page_map):
        writer.writerow([page, page_map[page]])

# ==================================================
# FINAL REPORT
# ==================================================
print("\n✅ EXTRACTION COMPLETE")
print(f"Pages extracted: {len(page_map)}/{TOTAL_PAGES}")
print(f"Saved CSV: {CSV_FILE}")

missing = [p for p in range(1, TOTAL_PAGES + 1) if p not in page_map]
if missing:
    print(f"⚠️ Missing pages: {missing}")
else:
    print("🎯 All pages successfully extracted")