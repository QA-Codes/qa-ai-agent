from selenium import webdriver
from selenium.webdriver.common.by import By


def run_test():
    driver = webdriver.Chrome()
    driver.get("https://example.com")

    # Sample test
    driver.find_element(By.TAG_NAME, "body")

    print("Page loaded successfully")
    driver.quit()