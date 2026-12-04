from selenium import webdriver
from selenium.webdriver import ActionChains
from selenium.webdriver.common.by import By
from webdriver_manager.chrome import ChromeDriverManager
import time
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

driver = webdriver.Chrome()
def setup_modual(module):
    driver = webdriver.Chrome()
    driver.implicitly_wait(100)
    driver.delete_all_cookies()
    driver.get("https://google.com")

def teardown(driver):
    driver.quit()

def test_google_titttle():
   assert driver.title == ""


def test_goggle_url():
     assert driver.current_url == "data"

