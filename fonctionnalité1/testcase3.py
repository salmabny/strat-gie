from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import InvalidElementStateException, ElementNotInteractableException, TimeoutException
import time

def test_case_3():
    driver = webdriver.Chrome()
    try:
        driver.get("https://practicetestautomation.com/practice-test-exceptions/")
        driver.maximize_window()
        driver.save_screenshot("TC3_initial.png")

        # Cliquer sur Edit pour activer le champ
        edit_button = WebDriverWait(driver, 10).until(
            EC.element_to_be_clickable((By.XPATH, "//button[text()='Edit']"))
        )
        edit_button.click()
        driver.save_screenshot("TC3_after_click_edit.png")

        input_field = WebDriverWait(driver, 10).until(
            EC.element_to_be_clickable((By.XPATH, "//input[@type='text']"))
        )

        try:
            input_field.clear()
            input_field.send_keys("Selenium Test")
            driver.save_screenshot("TC3_input_filled.png")
            print("SUCCESS: Text changed successfully")
        except InvalidElementStateException:
            print("INVALID ELEMENT STATE EXCEPTION")
            driver.save_screenshot("TC3_invalidstate.png")
        except ElementNotInteractableException:
            print("ELEMENT NOT INTERACTABLE EXCEPTION")
            driver.save_screenshot("TC3_not_interactable.png")

    finally:
        time.sleep(2)
        driver.quit()

if __name__ == "__main__":
    test_case_3()
