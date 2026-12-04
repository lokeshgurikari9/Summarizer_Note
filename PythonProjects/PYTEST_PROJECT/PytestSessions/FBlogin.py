from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()
driver.get("https://admin-demo.nopcommerce.com/login?returnUrl=%2Fadmin%2F")
driver.implicitly_wait(10000)
driver.find_element(By.NAME, "Email").send_keys("admin@yourstore.com")
driver.implicitly_wait(10000)
driver.find_element(By.NAME, "Password").send_keys("admin")
driver.implicitly_wait(1000)
driver.find_element(By.XPATH, '''//*[@id="main"]/div/section/div/div[2]/div[1]/div/form/div[3]/button''').click()
actual = driver.title
expcted = "nopCommerce demo store. Login"

if actual == expcted:
  print("the suite is good")
else:
    print("the suite is not good")
driver.implicitly_wait(100000)
driver.quit()

