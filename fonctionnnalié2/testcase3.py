from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException
import time

def test_newsletter_empty_email():
    driver = webdriver.Chrome()
    try:
        driver.get("https://practicetestautomation.com/")
        driver.maximize_window()
        driver.save_screenshot("TC_EmptyEmail_initial.png")

        name_field = WebDriverWait(driver, 10).until(
            EC.visibility_of_element_located((By.ID, "form_first_name_7"))
        )
        email_field = WebDriverWait(driver, 10).until(
            EC.visibility_of_element_located((By.ID, "form_email_7"))
        )
        submit_button = WebDriverWait(driver, 10).until(
            EC.element_to_be_clickable((By.CSS_SELECTOR, "input[data-automation-id='subscribe-submit-button']"))
        )

        # Laisser Email vide
        name_field.send_keys("Sallma")
        email_field.send_keys("")
        driver.save_screenshot("TC_EmptyEmail_filled.png")

        submit_button.click()
        driver.save_screenshot("TC_EmptyEmail_after_click.png")

        print(" Test Email vide exécuté (FAIL CONNEXION❌)")

    finally:
        time.sleep(2)
        driver.quit()

if __name__ == "__main__":
    test_newsletter_empty_email()
