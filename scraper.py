from bs4 import BeautifulSoup
import requests
from selenium import webdriver
from selenium_stealth import stealth
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options
from selenium import webdriver
from selenium_stealth import stealth
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

options = Options()
# 1. Enable headless mode (no window)
#options.add_argument("--headless=new")
options.add_argument("--window-size=1920,1080")
driver = webdriver.Chrome(options=options)

stealth(driver,
        languages=["en-US", "en"],
        vendor="Google Inc.",
        platform="Win64",
        webgl_vendor="Intel",
        renderer="Intel Iris",
        fix_hairline=True,
        )

driver.get("https://www.amazon.in")

input()
d = []
import time
import pickle
while True:
    
    try:
        time.sleep(2)
        lst, prices = driver.execute_script("""
        titles = []; prices = []; main = document.getElementsByClassName('a-section a-spacing-small a-spacing-top-small');
    for (i=1;i<=main.length-1;i++){
        //console.log(main[i]);
        try{
        title = main[i].getElementsByClassName('a-link-normal s-line-clamp-2 puis-line-clamp-3-for-col-4-and-8 s-link-style a-text-normal')[0].children[0].children[0].innerText;
        price = main[i].getElementsByClassName('a-price')[0].getElementsByClassName('a-offscreen')[0].innerText;
            titles.push(title);
        prices.push(price);
        }
        catch(e){}
        
    }
        return [titles, prices];""")
        #print(lst,prices)
        for i in range(len(lst)):
            #print(i.text)

            title = lst[i]
            price = prices[i]
            print(price)
            price = int(float(price[1:].replace(',','')))
            #print("Title",title)
            #print("Price",price)
            if {"title":title,"price":price} not in d:
                d.append({"title":title,"price":price})
            #print(i)
        print(len(d))
    except Exception as e:
        print(e)
    try:
        wait = WebDriverWait(driver, 10)
        # Amazon's standard next button selector
        next_button = wait.until(EC.presence_of_element_located((By.CSS_SELECTOR, 'a.s-pagination-next')))
        next_url = next_button.get_attribute("href")
        driver.get(next_url)
    except Exception as e:
        print("Next button not found or reached last page.")
        break
    print(next_url)
    next_url = next_url
    driver.get(next_url)

print(d)
import json
with open('data.json','w') as f:
    json.dump(d, f, indent=4)

import newthing