from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import ElementNotInteractableException, TimeoutException
import time

def test_case_2():
    driver = webdriver.Chrome()
    try:
        driver.get("https://practicetestautomation.com/practice-test-exceptions/")
        driver.maximize_window()
        driver.save_screenshot("TC2_initial.png")

        # Cliquer sur Add
        driver.find_element(By.XPATH, "//button[text()='Add']").click()
        driver.save_screenshot("TC2_after_click_add.png")

        # Attendre que Row 2 soit visible
        try:
            row2_input = WebDriverWait(driver, 10).until(
                EC.visibility_of_element_located((By.XPATH, "//div[@id='row2']/input"))
            )
            row2_input.send_keys("Bonjour Selenium")
            driver.save_screenshot("TC2_row2_filled.png")
            # Cliquer sur le bouton Save visible
            save_button = WebDriverWait(driver, 10).until(
                EC.element_to_be_clickable((By.XPATH, "//div[@id='row2']//button[text()='Save']"))
            )
            save_button.click()
            driver.save_screenshot("TC2_after_click_save.png")
            print("SUCCESS: Row 2 filled and saved")
        except ElementNotInteractableException:
            print("ELEMENT NOT INTERACTABLE EXCEPTION")
            driver.save_screenshot("TC2_not_interactable.png")
        except TimeoutException:
            print("TIMEOUT EXCEPTION")
            driver.save_screenshot("TC2_timeout.png")

    finally:
        time.sleep(2)
        driver.quit()

if __name__ == "__main__":
    test_case_2()
