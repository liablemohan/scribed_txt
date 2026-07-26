Below is a **clear, system-level flowchart** of your complete pipeline — based on your extraction + CSV + download + PDF workflow (including multi-document handling from your script ).

I’ll give you:

1. **Conceptual flowchart (easy to understand)**
2. **Technical flowchart (closer to code logic)**

---

# 🧭 1. Conceptual Flowchart (End-to-End Pipeline)

```text
START
  ↓
Load Document List (URLs + CSV + Page Count)
  ↓
FOR each Document
  ↓
Open Scribd URL in Browser
  ↓
Wait for Login / Page Load
  ↓
Load Existing CSV (if exists)
  ↓
Identify Missing Pages (gaps)
  ↓
Scroll Page Gradually (1 → N)
  ↓
Extract img.absimg URLs via JS
  ↓
Extract Page Number from URL
  ↓
Update page_map (avoid duplicates)
  ↓
Repeat until all scroll steps done
  ↓
Save Updated CSV
  ↓
Check Missing Pages
  ↓
END FOR
  ↓
Read CSV → (page_number, image_url)
  ↓
Sort by Page Number
  ↓
Download Images (1.png, 2.png, ...)
  ↓
Store in Folder
  ↓
Merge Images → PDF
  ↓
END
```

---

# ⚙️ 2. Technical Flowchart (Closer to Code Logic)

```text
START
  ↓
Initialize Selenium Driver
  ↓
FOR doc IN DOCUMENTS
  ↓
  Load Existing CSV → page_map
  ↓
  Compute Missing Pages
  ↓
  driver.get(url)
  ↓
  WAIT (LOGIN_WAIT)
  ↓
  FOR step = 1 → total_pages
      ↓
      Scroll(window.scrollTo)
      ↓
      WAIT (HUMAN_DELAY)
      ↓
      Execute JS:
          document.querySelectorAll('img')
      ↓
      FOR each img.src
          ↓
          IF '/images/' in src
              ↓
              Extract page via REGEX
              ↓
              IF page not in page_map
                  ↓
                  Add to page_map
      ↓
  END FOR
  ↓
  Save CSV(page_map)
  ↓
  Report Missing Pages
↓
END FOR
  ↓
Close Browser
  ↓
Read CSV → list(pages)
  ↓
Sort pages
  ↓
FOR each page
  ↓
Download image
  ↓
Save as page_number.png
↓
END FOR
  ↓
Load images via PIL
  ↓
Merge → PDF
  ↓
Save PDF
  ↓
END
```

---

# 🧠 Key System Insights (Important)

### 1. Two-phase architecture

```
PHASE 1 → Extraction (Selenium + JS)
PHASE 2 → Processing (Requests + PIL)
```

---

### 2. Core data structure

```python
page_map = {
    1: url1,
    2: url2,
    ...
}
```

This acts as:

* deduplicator
* ordering backbone
* recovery checkpoint

---

### 3. Recovery logic (very important)

From your script:

* Existing CSV is reused
* Only missing pages are filled
* Makes pipeline **fault-tolerant**

---

### 4. Why this pipeline is robust

| Problem              | Solution                  |
| -------------------- | ------------------------- |
| Lazy loading         | Scroll simulation         |
| DOM blocking         | JS execution              |
| Out-of-order loading | URL-based page extraction |
| Duplicates           | `page_map`                |
| Crash recovery       | CSV reuse                 |
| Ordering             | Sorting by page           |

---

# 🧩 If you want a visual diagram (optional)

I can generate:

* 🖼️ Image flowchart (PNG)
* 📊 Mermaid diagram (for docs)
* 🧱 Architecture diagram (pipeline-level)
* 🔄 State machine (advanced)

---

# ✅ One-line summary

> The system scrolls → extracts image URLs → reconstructs page order via filename → persists in CSV → downloads → merges into a PDF.

---

If you want, I can next:

* convert this into a **CLI tool**
* build a **GUI version**
* or optimize it to **10× faster (no scrolling via network capture)**
