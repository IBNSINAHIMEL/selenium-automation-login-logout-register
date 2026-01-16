from selenium import webdriver
from selenium.webdriver.common.by import By
import time
import random

# ===== CONFIG =====
BASE_URL = "http://localhost/Library_Project/"

REGISTER_URL = BASE_URL + "register.php"
LOGIN_URL = BASE_URL + "login.php"
LOGOUT_URL = BASE_URL + "logout.php"

# Generate random email for testing
random_number = random.randint(1000, 9999)
FULL_NAME = "ibnsina himel"
EMAIL = f"testuser{random_number}@example.com"
PASSWORD = "123456789"
# ===================

# Start Chrome driver
driver = webdriver.Chrome()
driver.maximize_window()

try:
    # ===== REGISTER =====
    driver.get(REGISTER_URL)
    time.sleep(2)

    driver.find_element(By.NAME, "name").send_keys(FULL_NAME)
    driver.find_element(By.NAME, "email").send_keys(EMAIL)
    driver.find_element(By.NAME, "password").send_keys(PASSWORD)
    driver.find_element(By.CSS_SELECTOR, "button[type='submit']").click()
    time.sleep(3)

    print(f"✅ Registered successfully with email: {EMAIL}")

    # ===== LOGIN =====
    driver.get(LOGIN_URL)
    time.sleep(2)
    driver.find_element(By.NAME, "email").send_keys(EMAIL)
    driver.find_element(By.NAME, "password").send_keys(PASSWORD)
    driver.find_element(By.CSS_SELECTOR, "button[type='submit']").click()
    time.sleep(3)

    print(f"✅ Logged in successfully with email: {EMAIL}")

    # ===== LOGOUT =====
    driver.get(LOGOUT_URL)
    time.sleep(2)
    print("✅ Logged out successfully")

finally:
    driver.quit()
