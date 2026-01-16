from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
import time
import os

# ====== CONFIG ======
LOGIN_URL = "http://localhost/Library_Project/login.php"
UPLOAD_URL = "http://localhost/Library_Project/upload.php"


EMAIL = "testuser9440@example.com"
PASSWORD = "123456789"

BOOK_TITLE = "The databasebook"
BOOK_DESCRIPTION = "A classic novel by F. Scott Fitzgerald."
BOOK_AUTHOR = "F. Scott Fitzgerald"
BOOK_CATEGORY = "Classic"
BOOK_ISBN = "978-0-7432-7356-4"

# Replace with the **full path** to your test files
COVER_IMAGE_PATH = r"F:\xampp\htdocs\Library_Project\admin\uploads\covers\BOOK.jpg"
PDF_FILE_PATH = r"F:\xampp\htdocs\Library_Project\admin\uploads\books\book.pdf"
# ====================

# Start WebDriver
driver = webdriver.Chrome()  # Make sure chromedriver is in PATH
driver.maximize_window()
driver.get(LOGIN_URL)
time.sleep(2)

# ===== LOGIN =====
driver.find_element(By.NAME, "email").send_keys(EMAIL)
driver.find_element(By.NAME, "password").send_keys(PASSWORD)
driver.find_element(By.CSS_SELECTOR, "button[type='submit']").click()
time.sleep(2)

# ===== GO TO UPLOAD PAGE =====
driver.get(UPLOAD_URL)
time.sleep(2)

# ===== FILL UP FORM =====
driver.find_element(By.ID, "book_title").send_keys(BOOK_TITLE)
driver.find_element(By.ID, "book_description").send_keys(BOOK_DESCRIPTION)
driver.find_element(By.ID, "book_author").send_keys(BOOK_AUTHOR)
driver.find_element(By.ID, "book_category").send_keys(BOOK_CATEGORY)
driver.find_element(By.ID, "book_isbn").send_keys(BOOK_ISBN)

# Upload files
driver.find_element(By.ID, "book_cover").send_keys(COVER_IMAGE_PATH)
driver.find_element(By.ID, "file").send_keys(PDF_FILE_PATH)

# ===== SUBMIT FORM =====
driver.find_element(By.CSS_SELECTOR, "button[type='submit']").click()
time.sleep(3)

# ===== CONFIRMATION =====
try:
    success_message = driver.find_element(By.XPATH, "//div[contains(text(),'Book added successfully')]").text
    print("✅ Success:", success_message)
except:
    print("❌ Upload may have failed or no confirmation message found.")

# Close browser
driver.quit()
