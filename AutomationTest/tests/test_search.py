from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
import time

def test_login():

    driver = webdriver.Chrome()
    driver.maximize_window()

    driver.get("https://sharesphere-donation-web.vercel.app/")

    time.sleep(2)

    # click explore items
    driver.find_element(By.XPATH, "//a[text()='Explore Items']").click()

    time.sleep(2)

    
    search_box=driver.find_element(By.XPATH, "//input").send_keys(
        "Jacket"
    )

    time.sleep(1)

    search_box.send_keys(Keys.ENTER)

    time.sleep(3)

    # ✅ verification
    assert "books" in driver.page_source.lower()

    print("Search working ✔")

    driver.quit()

