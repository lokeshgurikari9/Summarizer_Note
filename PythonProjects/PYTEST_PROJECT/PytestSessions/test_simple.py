from selenium import webdriver
from selenium.webdriver.common.by import By
import time

# Initialize the Chrome driver (make sure the driver executable is in your PATH)
driver = webdriver.Chrome()

try:
    # Navigate to a website
    url = "https://www.example.com"
    driver.get(url)

    # Get and print the page title
    page_title = driver.title
    print(f"Page Title: {page_title}")

    # Get and print the current URL
    current_url = driver.current_url
    print(f"Current URL: {current_url}")

finally:
    # Close the browser session
    driver.quit()


