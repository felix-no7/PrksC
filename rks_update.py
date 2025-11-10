
import requests
from bs4 import BeautifulSoup
import pandas as pd
import json
from selenium import webdriver
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.common.by import By
import time

phigros = r"https://wikiwiki.jp/phigros/%E3%83%AC%E3%83%99%E3%83%AB%E9%A0%86"

driver = webdriver.Chrome()
driver.get(phigros)

time.sleep(1)
print("start clicking")

levels = driver.find_elements(By.CSS_SELECTOR,"h3.accordion-header")
for i in range(17):
    levels[i].click()
    time.sleep(1)

    level = levels[i].find_element(By.XPATH, './ancestor::div[contains(@class,"accordion-container")]')
    h4s = level.find_elements(By.CSS_SELECTOR, 'h4.accordion-header')
    print(len(h4s))
    for h4 in h4s:
        h4.click()
        time.sleep(0.5)

    time.sleep(1)


time.sleep(10)

html = BeautifulSoup(requests.get(r"https://wikiwiki.jp/phigros/%E3%83%AC%E3%83%99%E3%83%AB%E9%A0%86").text,features="html.parser")

print(len(html.find_all("a",attrs={"class":"rel-wiki-page"})))