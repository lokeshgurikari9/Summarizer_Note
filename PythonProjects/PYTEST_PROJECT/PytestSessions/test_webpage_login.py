from selenium import webdriver
from selenium.webdriver import ActionChains
from selenium.webdriver.common.by import By
from webdriver_manager.chrome import ChromeDriverManager
import time
def test_google():
 driver = webdriver.Chrome()
#driver.get("http://localhost:8080")
 driver.get("https://www.google.com")
 driver.implicitly_wait(10000)
 assert driver.title == "Google"
 driver.quit()

def test_instagram():
 driver = webdriver.Chrome()
     # driver.get("http://localhost:8080")
 driver.get("https://www.instagram.com")
 driver.implicitly_wait(10000)
 assert driver.title == "Instagram"
 driver.quit()

def test_facebook():
 driver = webdriver.Chrome()
         # driver.get("http://localhost:8080")
 driver.get("https://www.facebook.com")
 driver.implicitly_wait(10000)
 assert driver.title == "Facebook – log in or sign up"
 driver.quit()

def test_gmail():
 driver = webdriver.Chrome()
             # driver.get("http://localhost:8080")
 driver.get("https://www.gmail.com")
 driver.implicitly_wait(10000)
 assert driver.title == "Gmail"
 driver.quit()

