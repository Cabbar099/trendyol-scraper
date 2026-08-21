import json
import time
from bs4 import BeautifulSoup
from selenium import webdriver
from selenium.webdriver.chrome.options import Options

options = Options()
options.add_argument("--start-maximized")
options.add_argument("--disable-blink-features=AutomationControlled")

print("Opening Chrome and navigating to Trendyol...")
driver = webdriver.Chrome(options=options)

url = "https://www.trendyol.com/sr?q=iphone"
driver.get(url)

# Wait for the page to load completely
time.sleep(4)

# While loop variables for scrolling through the page
scroll_pause_time = 2  # Pause time after each scroll
scroll_step = 1000  # Pixels to scroll down in each step
current_position = 0  # Starting position

print("Scrolling down step-by-step...")

for page in range(1, 5):
    # Increment current position by 1000 pixels
    current_position += scroll_step

    # Scroll down the browser step-by-step
    driver.execute_script(f"window.scrollTo(0, {current_position});")

    # Wait for products to load
    time.sleep(scroll_pause_time)

    # Get current maximum height of the page
    max_height = driver.execute_script("return document.body.scrollHeight")

    # Stop loop if current position exceeds total height
    if current_position >= max_height:
        print("Reached bottom of page, product loading complete!")
        break

time.sleep(3)

html_content = driver.page_source
driver.quit()

print("Parsing data with BeautifulSoup...")
soup = BeautifulSoup(html_content, "html.parser")

# Search matching Trendyol's product card structure
items = soup.find_all("a", class_="product-card")

products = []

for item in items:
    # Brand and Name
    brand_elem = item.find("span", class_="product-brand")
    name_elem = item.find("span", class_="product-name")

    if brand_elem is not None:
        brand = brand_elem.text.strip()
    else:
        brand = ""

    if name_elem is not None:
        name = name_elem.text.strip()
    else:
        name = ""

    full_title = f"{brand} {name}".strip()

    # Price (using find instead of find_all)
    price_elem = item.find("div", class_="sale-price")

    # Fallback to price-promote class if sale-price is missing
    if price_elem is None:
        price_elem = item.find("div", class_="price-promote")

    if price_elem is not None:
        price = price_elem.text.strip()
    else:
        price = None

    # Link
    link_elem = item.get("href", "")
    if link_elem.startswith("http"):
        link = link_elem
    else:
        link = f"https://www.trendyol.com{link_elem}"

    if full_title and price:
        products.append({"title": full_title, "price": price, "url": link})

# Save to file
with open("trendyol_iphones_accessories.json", "w", encoding="utf-8") as f:
    json.dump(products, f, ensure_ascii=False, indent=4)

print(
    f"\nSuccess! Total {len(products)} Trendyol products saved to"
    " 'trendyol_iphones_accessories.json'."
)
