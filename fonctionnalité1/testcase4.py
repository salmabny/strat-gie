from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import StaleElementReferenceException, TimeoutException, NoSuchElementException
import time

def test_case_4():
    driver = webdriver.Chrome()
    try:
        driver.get("https://practicetestautomation.com/practice-test-exceptions/")
        driver.maximize_window()
        driver.save_screenshot("TC4_initial.png")

        # Trouver l'élément instructions
        instructions = WebDriverWait(driver, 10).until(
            EC.presence_of_element_located((By.ID, "instructions"))
        )
        print("Instructions text before adding row:", instructions.text)
        driver.save_screenshot("TC4_instructions.png")

        # Cliquer sur Add
        driver.find_element(By.XPATH, "//button[text()='Add']").click()
        driver.save_screenshot("TC4_after_click_add.png")

        # Vérifier StaleElementReferenceException
        try:
            print(instructions.text)
        except StaleElementReferenceException:
            print("SUCCESS: Instructions element no longer attached to DOM")
            driver.save_screenshot("TC4_stale.png")

    finally:
        time.sleep(2)
        driver.quit()

if __name__ == "__main__":
    test_case_4()
