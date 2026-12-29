from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

driver = webdriver.Chrome()
espera = WebDriverWait(driver, 10)

driver.get("https://quotes.toscrape.com/scroll")
citas = (By.CSS_SELECTOR, "div.quote")
espera.until(EC.presence_of_element_located(citas))
antes = len(driver.find_elements(*citas))

driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")
espera.until(lambda d: len(d.find_elements(*citas)) > antes)
print(antes, "->", len(driver.find_elements(*citas)))

driver.quit()
