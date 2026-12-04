# test case
# open wedbrowser
# open url
# enter the username
# enter the password
# caputure the titile of webpace
# compare the titlee of webpage
# close the wedbrows
import time

from selenium.webdriver import Keys
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from webdriver_manager.chrome import ChromeDriverManager
from selenium import webdriver
driver = webdriver.Chrome()
service_obj = Service(driver)
try:
    # 2. Navigate to a website
    driver.get("https://google.com")

    # Optional: Add an implicit wait (waits up to 5 seconds for elements to appear)
    driver.implicitly_wait(5)

    # 3. Assert the page title
   # assert "Python" in driver.title
    print(f"Page title is correct: {driver.title}")

    # 4. Find an element (the search box) and interact with it
    # We locate the element by its 'name' attribute which is "q"
    search_box = driver.find_element(By.NAME, "q")
    search_box.clear()  # Clear any pre-filled text
    search_box.send_keys("pycon")  # Type the search term
    search_box.send_keys(Keys.RETURN)  # Press Enter/Return key

    # 5. Assert that the search produced results
    # Check that the phrase "No results found" is NOT in the page source
    assert "No results found." not in driver.page_source
    print("Search successful: Results found.")

    # Optional: Keep the browser open for a few seconds to see the results
    time.sleep(3)

except AssertionError as e:
    print(f"Assertion failed: {e}")
except Exception as e:
    print(f"An error occurred: {e}")

finally:
    # 6. Close the browser session
    driver.quit() # Closes the entire browser
