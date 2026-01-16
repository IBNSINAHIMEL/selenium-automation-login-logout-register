from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
import time

# ========== CONFIG ==========
URL = "http://localhost/Library_Project/request.php"  # তোমার local URL
EMAIL = "testuser9440@example.com"
PASSWORD = "123456789"             # login password

BOOK_TITLE = "The databasebook"
BOOK_ISBN = "978-0-7432-7356-4"
REQUEST_DETAILS = "I need this book for my project."

# ============================

# Start Chrome driver
driver = webdriver.Chrome()  # ensure chromedriver is in PATH
driver.get("http://localhost/Library_Project/login.php")

time.sleep(2)

# ===== LOGIN =====
driver.find_element(By.NAME, "email").send_keys(EMAIL)
driver.find_element(By.NAME, "password").send_keys(PASSWORD)
driver.find_element(By.CSS_SELECTOR, "button[type='submit']").click()

time.sleep(2)

# ===== GO TO REQUEST PAGE =====
driver.get(URL)
time.sleep(2)

# Fill request form
driver.find_element(By.NAME, "book_title").send_keys(BOOK_TITLE)
driver.find_element(By.NAME, "combined_isbn").send_keys(BOOK_ISBN)
driver.find_element(By.NAME, "request_details").send_keys(REQUEST_DETAILS)

# Submit request
driver.find_element(By.CSS_SELECTOR, "button[type='submit']").click()

time.sleep(2)

# ✅ Optional: print confirmation
print("Book request submitted successfully!")

# Close browser
driver.quit()
