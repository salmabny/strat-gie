from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException
import time

def test_newsletter_positive():
    driver = webdriver.Chrome()
    try:
        driver.get("https://practicetestautomation.com/")
        driver.maximize_window()
        driver.save_screenshot("TC_Positive_initial.png")

        # Localiser les champs Nom et Email
        name_field = WebDriverWait(driver, 10).until(
            EC.visibility_of_element_located((By.ID, "form_first_name_7"))
        )
        email_field = WebDriverWait(driver, 10).until(
            EC.visibility_of_element_located((By.ID, "form_email_7"))
        )
        submit_button = WebDriverWait(driver, 10).until(
            EC.element_to_be_clickable((By.CSS_SELECTOR, "input[data-automation-id='subscribe-submit-button']"))
        )

        # Remplir les champs
        name_field.send_keys("Sallma")
        email_field.send_keys("sallma@example.com")
        driver.save_screenshot("TC_Positive_filled.png")

        # Cliquer sur submit (en pratique le CAPTCHA bloque l'envoi, donc juste test UI)
        submit_button.click()
        driver.save_screenshot("TC_Positive_after_click.png")

        print(" Test positif exécuté (PASS ✅)")

    finally:
        time.sleep(2)
        driver.quit()

if __name__ == "__main__":
    test_newsletter_positive()
