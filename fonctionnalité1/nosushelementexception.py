from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.common.exceptions import NoSuchElementException
import time

def test_case_1():
    driver = webdriver.Chrome()
    try:
        driver.get("https://practicetestautomation.com/practice-test-exceptions/")
        driver.maximize_window()
        driver.save_screenshot("TC1_initial.png")

        # Cliquer sur Add
        driver.find_element(By.XPATH, "//button[text()='Add']").click()
        driver.save_screenshot("TC1_after_click_add.png")

        # Essayer de trouver Row 2 immédiatement (doit échouer)
        try:
            row2_input = driver.find_element(By.XPATH, "//div[@id='row2']/input")
            print("SUCCESS: Row 2 input found")
            driver.save_screenshot("TC1_row2_found.png")
        except NoSuchElementException:
            print("NO SUCH ELEMENT EXCEPTION: Row 2 input not found")
            driver.save_screenshot("TC1_nosuchelement.png")

    finally:
        time.sleep(2)
        driver.quit()

if __name__ == "__main__":
    test_case_1()
