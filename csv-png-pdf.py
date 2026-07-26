import csv
import os
import requests
from PIL import Image
from io import BytesIO

# ==================================================
# CONFIGURATION
# ==================================================
CSV_FILE = "scribd_page_urls.csv"   # your CSV file
OUTPUT_FOLDER = "downloaded_pages"
PDF_OUTPUT = "final_output.pdf"

os.makedirs(OUTPUT_FOLDER, exist_ok=True)

# ==================================================
# STEP 1: READ CSV
# ==================================================
pages = []

with open(CSV_FILE, newline='', encoding='utf-8') as f:
    reader = csv.DictReader(f)
    for row in reader:
        page = int(row["page_number"])
        url = row["image_url"]
        pages.append((page, url))

# Ensure correct order
pages.sort(key=lambda x: x[0])

print(f"📄 Total pages found: {len(pages)}")

# ==================================================
# STEP 2: DOWNLOAD IMAGES
# ==================================================
image_paths = []

for page, url in pages:
    filename = os.path.join(OUTPUT_FOLDER, f"{page}.png")

    if not os.path.exists(filename):
        print(f"⬇️ Downloading page {page}")

        try:
            response = requests.get(url, timeout=60)
            response.raise_for_status()

            # Convert to image
            img = Image.open(BytesIO(response.content)).convert("RGB")
            img.save(filename, "PNG")

        except Exception as e:
            print(f"❌ Failed page {page}: {e}")
            continue

    image_paths.append(filename)

print("✅ Download complete")

# ==================================================
# STEP 3: MERGE INTO PDF
# ==================================================
print("📘 Creating PDF...")

images = []

for path in image_paths:
    try:
        img = Image.open(path).convert("RGB")
        images.append(img)
    except Exception as e:
        print(f"⚠️ Skipping {path}: {e}")

if images:
    images[0].save(
        PDF_OUTPUT,
        save_all=True,
        append_images=images[1:]
    )

    print(f"🎉 PDF created: {PDF_OUTPUT}")
else:
    print("❌ No images to merge")
    