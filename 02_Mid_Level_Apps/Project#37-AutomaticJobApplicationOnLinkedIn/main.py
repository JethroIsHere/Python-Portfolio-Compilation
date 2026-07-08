from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import NoSuchElementException

import time
import os, dotenv

dotenv.load_dotenv(dotenv_path="secrets.env")

email = os.environ.get("EMAIL")
password = os.environ.get("PASSWORD")

options = webdriver.ChromeOptions()
options.add_experimental_option("detach", True)
driver = webdriver.Chrome(options=options)

def applytoOne(email_, password_):
    driver.get("https://www.linkedin.com/jobs/search/?currentJobId=4249598442&f_AL=true&geoId=101177187&keywords=Python%20developer&origin=JOB_SEARCH_PAGE_JOB_FILTER&refresh=true")

    time.sleep(20)

    # Click the "Sign in with Google" button
    try:
        sign_in_button = WebDriverWait(driver, 20).until(
            EC.element_to_be_clickable((By.XPATH, '//*[@id="base-contextual-sign-in-modal"]/div/section/div/div/div/div[1]/div'))
        )
        sign_in_button.click()
        print("Clicked Sign in with Google")
    except:
        print("Sign in with Google button not found.")

    original_window = driver.current_window_handle

    # Wait for new window and switch to it
    WebDriverWait(driver, 20).until(lambda d: len(d.window_handles) > 1)
    for handle in driver.window_handles:
        if handle != original_window:
            driver.switch_to.window(handle)
            break

    # Wait and enter email
    email_input = WebDriverWait(driver, 20).until(
        EC.presence_of_element_located((By.ID, "identifierId"))
    )
    email_input.send_keys(email_)
    driver.find_element(By.ID, "identifierNext").click()

    password_input = WebDriverWait(driver, 20).until(
        EC.visibility_of_element_located((By.NAME, "Passwd"))
    )
    password_input.send_keys(password_)
    driver.find_element(By.ID, "passwordNext").click()

    # After login is complete, switch back to the LinkedIn tab
    time.sleep(5)
    driver.switch_to.window(original_window)
    print("🔁 Switched back to LinkedIn job window.")
    driver.execute_script("window.scrollBy(0, 500);")
    time.sleep(5)

    try:
        save_button = WebDriverWait(driver, 20).until(
            EC.element_to_be_clickable((By.XPATH, "//button[.//span[text()='Save']]"))
        )
        driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", save_button)
        save_button.click()
        print("✅ Save button clicked")
    except Exception as e:
        print("❌ Save button not found or not clickable:", e)

    company_link = driver.find_elements(
        By.XPATH, "//a[contains(@href, '/company/') and contains(@href, '/life')]"
    )[0]
    company_link.click()

    # Wait for company page to load
    time.sleep(5)  # or use wait for page element to confirm load

    # Wait for and click the Follow button
    try:
        follow_button = WebDriverWait(driver, 10).until(
            EC.element_to_be_clickable((By.XPATH, "//button[.//span[text()='Follow']]"))
        )
        driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", follow_button)
        follow_button.click()
        print("✅ Followed company.")
    except:
        print("❌ Follow button not found or already followed.")

applytoOne(email, password)

#taroy19433@calorpg.com