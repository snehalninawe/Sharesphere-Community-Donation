from selenium import webdriver
from selenium.webdriver.common.by import By
import time

def test_login():

    driver = webdriver.Chrome()
    driver.maximize_window()

    driver.get("https://sharesphere-donation-web.vercel.app/")

    time.sleep(2)

    # click login
    driver.find_element(By.XPATH, "//a[text()='Login']").click()

    time.sleep(2)

    # ✅ correct email locator
    driver.find_element(By.NAME, "emailcont").send_keys(
        "ninawesnehal3108@gmail.com"
    )

    driver.find_element(By.NAME, "password").send_keys(
        "snehal123"
    )

    driver.find_element(By.TAG_NAME, "button").click()

    time.sleep(4)

    print("CURRENT URL:", driver.current_url)

    # ✅ better check (safe)
    assert "login" not in driver.current_url.lower()

    driver.quit()