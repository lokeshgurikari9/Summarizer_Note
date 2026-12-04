from selenium import webdriver

driver = None
def setup_modual(module):
    driver = webdriver.Chrome()
    driver.implicitly_wait(100)
    driver.delete_all_cookies()
    driver.get("https://www.google.com")

def teardown(driver):
    driver.quit()

def test_google_titttle():
   assert driver.title == "Google"


def test_goggle_url():
     assert driver.current_url == "https://www.google.com/?gws_rd=ssl"

