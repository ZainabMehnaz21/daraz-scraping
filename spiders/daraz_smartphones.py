import asyncio
import json
import re
from playwright.async_api import async_playwright

async def scrape_smartphones():
    base_url = "https://www.daraz.pk/smartphones/?page={}"
    all_products = []
    page_num = 1

    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=True)
        context = await browser.new_context(
            user_agent="Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
                       "AppleWebKit/537.36 (KHTML, like Gecko) "
                       "Chrome/139.0.0.0 Safari/537.36"
        )
        page = await context.new_page()

        while True:
            url = base_url.format(page_num)
            print(f"📄 Fetching page {page_num}: {url}")
            await page.goto(url, timeout=60000)

            try:
                await page.wait_for_selector("div.Bm3ON", timeout=20000)
                print("✅ Selector found!")
            except:
                print(f"❌ No products found on page {page_num}, stopping.")
                break

            product_cards = await page.query_selector_all("div.Bm3ON")
            if not product_cards:
                break

            for card in product_cards:
                try:
                    # URL & Title
                    url_el = await card.query_selector("div.RfADt a[href]")
                    url_attr = await url_el.get_attribute("href") if url_el else ""
                    title_el = await card.query_selector("div.RfADt a[title]")
                    title = await title_el.get_attribute("title") if title_el else ""

                    # Price
                    price_el = await card.query_selector("span.ooOxS")
                    price = await price_el.inner_text() if price_el else ""

                    # Image
                    img_el = await card.query_selector("div._95X4G img")
                    image = await img_el.get_attribute("src") if img_el else ""

                    # Location
                    loc_el = await card.query_selector("span.oa6ri")
                    location = await loc_el.inner_text() if loc_el else ""

                    # Sold
                    sold_el = await card.query_selector("span._1cEkb span")
                    sold = await sold_el.inner_text() if sold_el else ""

                    # Rating stars
                    rating_els = await card.query_selector_all("div.mdmmT._32vUv i")
                    rating = len(rating_els) if rating_els else 0

                    # Reviews
                    rev_el = await card.query_selector("div.mdmmT._32vUv span.qzqFw")
                    reviews = await rev_el.inner_text() if rev_el else "0"

                    # Extract RAM/ROM from title if available
                    ram_rom_match = re.search(r'(\d+\s*GB\s*RAM\s*\+\s*\d+\s*GB\s*ROM)', title, re.IGNORECASE)
                    ram_rom = ram_rom_match.group(1) if ram_rom_match else ""

                    product_data = {
                        "title": title.strip(),
                        "url": "https:" + url_attr if url_attr and url_attr.startswith("//") else url_attr,
                        "price": price.strip(),
                        "image": image.strip(),
                        "sold": sold.strip(),
                        "rating": rating,
                        "reviews": reviews.strip(),
                        "location": location.strip(),
                        "ram_rom": ram_rom.strip()
                    }

                    all_products.append(product_data)

                except Exception as e:
                    print(f"⚠ Error parsing product: {e}")

            print(f"✅ Page {page_num} -> Collected {len(product_cards)} products. Total so far: {len(all_products)}")
            page_num += 1

        await browser.close()

    with open("daraz_all_smartphones_full.json", "w", encoding="utf-8") as f:
        json.dump(all_products, f, ensure_ascii=False, indent=2)

    print(f"🎯 Scraped {len(all_products)} products. Saved to daraz_all_smartphones_full.json")


if __name__ == "__main__":
    asyncio.run(scrape_smartphones())
