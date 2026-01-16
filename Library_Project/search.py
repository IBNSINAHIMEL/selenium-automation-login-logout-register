from selenium import webdriver
from selenium.webdriver.common.by import By
import time

# ====== CONFIG ======
BOOKS_URL = "http://localhost/Library_Project/books.php"
SEARCH_ISBN = "978-0-7432-7356-4"  # Replace with any ISBN you want to test
# ====================

# Start WebDriver
driver = webdriver.Chrome()  # Ensure chromedriver is in PATH
driver.maximize_window()
driver.get(BOOKS_URL)
time.sleep(2)

# ===== SEARCH ISBN =====
search_box = driver.find_element(By.NAME, "search")
search_box.clear()
search_box.send_keys(SEARCH_ISBN)

# Click search button
driver.find_element(By.CSS_SELECTOR, "button[type='submit']").click()
time.sleep(2)

# ===== CONFIRM RESULTS =====
try:
    table = driver.find_element(By.CLASS_NAME, "book-table")
    rows = table.find_elements(By.TAG_NAME, "tr")
    if len(rows) > 1:
        print(f"✅ Search results found for ISBN: {SEARCH_ISBN}")
        for row in rows[1:]:  # Skip header
            cols = row.find_elements(By.TAG_NAME, "td")
            title = cols[1].text
            author = cols[2].text
            isbn = cols[3].text
            print(f"Title: {title}, Author: {author}, ISBN: {isbn}")
    else:
        print(f"❌ No results found for ISBN: {SEARCH_ISBN}")
except:
    print(f"❌ No table found or search failed for ISBN: {SEARCH_ISBN}")

# Close browser
driver.quit()
