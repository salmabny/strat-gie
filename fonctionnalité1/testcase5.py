from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException
import time

def test_case_5():
    driver = webdriver.Chrome()
    try:
        driver.get("https://practicetestautomation.com/practice-test-exceptions/")
        driver.maximize_window()
        driver.save_screenshot("TC5_initial.png")

        # Cliquer sur Add
        driver.find_element(By.XPATH, "//button[text()='Add']").click()
        driver.save_screenshot("TC5_after_click_add.png")

        # Timeout trop court (3s)
        try:
            row2_input = WebDriverWait(driver, 3).until(
                EC.visibility_of_element_located((By.XPATH, "//div[@id='row2']/input"))
            )
            print("SUCCESS: Row 2 input is displayed")
            driver.save_screenshot("TC5_row2_displayed.png")
        except TimeoutException:
            print("TIMEOUT EXCEPTION: Row 2 input did not appear within 3 seconds")
            driver.save_screenshot("TC5_timeout.png")

    finally:
        time.sleep(2)
        driver.quit()

if __name__ == "__main__":
    test_case_5()
