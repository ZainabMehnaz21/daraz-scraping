import json

RAW_FILE = "daraz_all_smartphones_full.json"   # your scraper output
CLEAN_FILE = "daraz_smartphones_cleaned.json"  # cleaned result

def clean_data():
    # load raw json
    with open(RAW_FILE, "r", encoding="utf-8") as f:
        data = json.load(f)

    print(f"📦 Loaded {len(data)} raw products from {RAW_FILE}")

    cleaned = []
    seen_urls = set()

    for p in data:
        # fill empty fields with "N/A"
        for field in ["title", "price", "url", "sold", "location", "ram_rom", "reviews", "rating", "image"]:
            if not p.get(field) or str(p.get(field)).strip() == "":
                p[field] = "N/A"

        # remove duplicates (based on URL)
        if p["url"] in seen_urls:
            continue
        seen_urls.add(p["url"])

        # shorten very long product names
        if len(p["title"]) > 80:
            p["title"] = p["title"][:77] + "..."

        cleaned.append(p)

    # save cleaned
    with open(CLEAN_FILE, "w", encoding="utf-8") as f:
        json.dump(cleaned, f, ensure_ascii=False, indent=2)

    print(f"✨ Cleaned {len(cleaned)} products -> {CLEAN_FILE}")

if __name__ == "__main__":
    clean_data()
