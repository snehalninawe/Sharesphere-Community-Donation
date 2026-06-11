# from selenium import webdriver
# from selenium.webdriver.common.by import By
# from selenium.webdriver.support.ui import Select
# import time

# def test_login():

#     driver = webdriver.Chrome()
#     driver.maximize_window()

#     driver.get("https://sharesphere-donation-web.vercel.app/")

#     time.sleep(2)

#     # click donate items
#     driver.find_element(By.XPATH, "//a[text()='Donate Item']").click()

#     time.sleep(2)

    
#     title=driver.find_element(By.NAME, "title").send_keys(
#         "Jacket"
#     )
    
#     descp=driver.find_element(By.NAME, "description").send_keys(
#         "Leather Jacket in good condition"
#     )

#     dropdown=Select (driver.find_element(By.NAME, "category"))
#     #select options by visible,text,value and index
#     dropdown.select_by_visible_text("📚 Books")
#     print("Selected Option: ",dropdown.first_selected_option.text)

#     time.sleep(2)

#     dropdown.select_by_value("👕 Clothes")
#     print("Selected Option: ",dropdown.first_selected_option.text)

#     time.sleep(2)

#     dropdown.select_by_value("📱 Electronics")
#     print("Selected Option: ",dropdown.first_selected_option.text)
    
#     dropdown.select_by_value("📦 Others")
#     print("Selected Option: ",dropdown.first_selected_option.text)
    

#     time.sleep(3)

#     # ✅ verification
#     assert "success" in driver.page_source.lower()

#     print("Donation working ✔")

#     driver.quit()


from selenium import webdriver
from selenium.webdriver.common.by import By
import time

def test_login():

    driver = webdriver.Chrome()
    driver.maximize_window()

    driver.get("https://sharesphere-donation-web.vercel.app/")

    time.sleep(2)

    driver.find_element(By.XPATH, "//a[text()='Donate Item']").click()

    time.sleep(2)

    driver.find_element(By.NAME, "title").send_keys("Jacket")

    driver.find_element(By.NAME, "description").send_keys(
        "Leather Jacket in good condition"
    )

    # 👉 STEP 1: click dropdown (open it)
    driver.find_element(By.NAME, "category").click()

    time.sleep(1)

    # 👉 STEP 2: click option like human
    driver.find_element(By.XPATH, "//*[text()='👕 Clothes']").click()

    print("Clothes selected ✔")

    time.sleep(2)
    
    # 👉 IMAGE UPLOAD
    driver.find_element(By.XPATH, "//input[@type='file']").send_keys(
        "C:\\Users\\Snehal Ninawe\\OneDrive\\Desktop\\jacket.webp"
    )

    time.sleep(2)

    # submit button
    driver.find_element(By.XPATH, "//button[@type='submit']").click()

    time.sleep(3)

    # verification
    assert "success" in driver.page_source.lower()

    print("Donation working ✔")

    driver.quit()