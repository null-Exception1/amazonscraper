from selenium import webdriver
from selenium_stealth import stealth
from selenium.webdriver.common.by import By
import time
class chet:
    def __init__(self,driver):
        self.driver = driver
        self.limit = 0
    def init(self):

        stealth(self.driver,
        languages=["en-US", "en"],
        vendor="Google Inc.",
        platform="Win32",
        webgl_vendor="Intel Inc.",
        renderer="Intel Iris OpenGL Engine",
        fix_hairline=True,
        )

        
        self.driver.delete_all_cookies()
        self.driver.get("https://talkai.info/")
        time.sleep(3)
        self.driver.execute_script('document.querySelector("body > section.main > div.container2 > div.main__bottom > div.main__bottom__buttons.row > a.btn.try").click();')
        
    def ask_chatgpt(self, words):
        global driver 
        self.limit += 1
        if self.limit == 8:
            self.driver.delete_all_cookies()
            
            self.driver.get("https://www.google.com/search?q=talkai")
            self.driver.execute_script('document.querySelector("#rso > div.MjjYud > div > div > div > div > div > div > div > div:nth-child(1) > div:nth-child(2) > div > div > span > a").click();')
        
            
            self.limit = 1
        self.driver.find_element(By.CLASS_NAME, "chat__textarea").send_keys(words.replace('\n',' '))
        self.driver.execute_script('document.querySelector("#form > form > div > button").click();')
        txt = self.driver.execute_script("return document.getElementsByClassName('bot-message')[document.getElementsByClassName('bot-message').length-1].innerText;")[9:]
        import time
        last_txt = "."
        while last_txt != txt:
            last_txt = txt
            time.sleep(2)
            
            txt = self.driver.execute_script("return document.getElementsByClassName('bot-message')[document.getElementsByClassName('bot-message').length-1].innerText;")[9:]
            
        return txt
