import requests
from bs4 import BeautifulSoup
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
import time
import os, dotenv

dotenv.load_dotenv(dotenv_path="secrets.env")

def content():
    url = "https://appbrewery.github.io/Zillow-Clone/"

    headers = {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
                      "(KHTML, like Gecko) Chrome/100.0.4896.127 Safari/537.36"
    }
    response = requests.get(url, headers=headers)
    html = response.text

    soup = BeautifulSoup(html, "html.parser")

    prices = []
    links = []
    addresses = []

    price = soup.find_all("span", class_="PropertyCardWrapper__StyledPriceLine")
    for p in price:
        price_text= p.text.split("/")[0].split("+")[0]
        print(price_text)
        prices.append(price_text)

    link = soup.find_all("a", class_="property-card-link")
    for l in link:
        link_text = l.get("href")
        print(l.get("href"))
        links.append(link_text)

    address = soup.find_all("address")
    for a in address:
        address_text = a.text.lstrip().rstrip()
        print(address_text)
        addresses.append(address_text)

    return prices, links, addresses

contents = content()
prices_ = contents[0]
links_ = contents[1]
addresses_ = contents[2]


def fill(a, p, l):
    options = webdriver.ChromeOptions()
    options.add_experimental_option("detach", True)

    driver = webdriver.Chrome(options=options)

    for address_, price_, link_ in zip(a, p, l):
        driver.get(os.environ.get("GOOGLE_FORM_LINK"))
        time.sleep(5)

        address = driver.find_element(By.XPATH, "/html/body/div/div[2]/form/div[2]/div/div[2]/div[1]/div/div/div[2]/div/div[1]/div/div[1]/input")
        address.send_keys(address_)

        price = driver.find_element(By.XPATH, "/html/body/div/div[2]/form/div[2]/div/div[2]/div[2]/div/div/div[2]/div/div[1]/div/div[1]/input")
        price.send_keys(price_)

        link = driver.find_element(By.XPATH, "/html/body/div/div[2]/form/div[2]/div/div[2]/div[3]/div/div/div[2]/div/div[1]/div/div[1]/input")
        link.send_keys(link_)

        submit = driver.find_element(By.XPATH, "/html/body/div/div[2]/form/div[2]/div/div[3]/div[1]/div[1]/div")
        submit.click()
        time.sleep(2)

fill(addresses_, prices_, links_)

