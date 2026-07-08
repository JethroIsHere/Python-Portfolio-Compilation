from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

import time
import os, dotenv

dotenv.load_dotenv(dotenv_path="secrets.env")

chrome_options = webdriver.ChromeOptions()
chrome_options.add_experimental_option("detach", True)

class InstagramFollowingBot:
    def __init__(self):
        self.driver = webdriver.Chrome(options=chrome_options)
        self.username = os.environ.get("USERNAME_")
        self.password = os.environ.get("PASSWORD")
        self.account = os.environ.get("ACCOUNT")

    def InstaFollower(self):
        self.driver.get("https://www.instagram.com/?flo=true")
        time.sleep(15)

        username = self.driver.find_element(By.XPATH, "/html/body/div[1]/div/div/div[2]/div/div/div[1]/div[1]/div/section/main/article/div[2]/div[1]/div[2]/div/form/div[1]/div[1]/div/label/input")
        username.send_keys(self.username)

        password = self.driver.find_element(By.XPATH, "/html/body/div[1]/div/div/div[2]/div/div/div[1]/div[1]/div/section/main/article/div[2]/div[1]/div[2]/div/form/div[1]/div[2]/div/label/input")
        password.send_keys(self.password)

        log_in = self.driver.find_element(By.XPATH, "/html/body/div[1]/div/div/div[2]/div/div/div[1]/div[1]/div/section/main/article/div[2]/div[1]/div[2]/div/form/div[1]/div[3]")
        log_in.click()
        time.sleep(15)

        search = self.driver.find_element(By.XPATH, "/html/body/div[1]/div/div/div[2]/div/div/div[1]/div[1]/div[2]/div/div/div/div/div[2]/div[2]/span/div/a/div")
        search.click()
        time.sleep(15)

        search_input = self.driver.find_element(By.XPATH, "/html/body/div[1]/div/div/div[2]/div/div/div[1]/div[1]/div[2]/div/div/div[2]/div/div/div/div[2]/div/div/div[1]/div/div/input")
        search_input.send_keys(self.account)
        time.sleep(5)

        search_click = self.driver.find_element(By.XPATH, "/html/body/div[1]/div/div/div[2]/div/div/div[1]/div[1]/div[2]/div/div/div[2]/div/div/div/div[2]/div/div/div[2]/div/a[1]/div[1]")
        search_click.click()
        time.sleep(15)

        followers = self.driver.find_element(By.XPATH, "/html/body/div[1]/div/div/div[2]/div/div/div[1]/div[2]/div/div[1]/section/main/div/header/section[3]/ul/li[2]")
        followers.click()
        time.sleep(5)

        scroll = self.driver.find_element(By.XPATH, "/html/body/div[5]/div[2]/div/div/div[1]/div/div[2]/div/div/div/div/div[2]/div/div/div[2]")

        # Scroll the popup several times to load more users
        for _ in range(2):  # You can increase the range for more scrolling
            self.driver.execute_script(
                "arguments[0].scrollTop = arguments[0].scrollHeight", scroll
            )
            time.sleep(5)

        # Find all full-XPath follow buttons
        follow_buttons = self.driver.find_elements(By.CLASS_NAME, "_acan")

        # Click each "Follow" button
        for button in follow_buttons:
            try:
                button.click()
                time.sleep(2)
            except Exception as e:
                print(f"Skipped one: {e}")
                continue



me = InstagramFollowingBot()
me.InstaFollower()
