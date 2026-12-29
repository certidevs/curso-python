from bs4 import BeautifulSoup
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

driver = webdriver.Chrome()
driver.get("https://quotes.toscrape.com/js/")
WebDriverWait(driver, 10).until(
    EC.presence_of_element_located((By.CSS_SELECTOR, "div.quote"))
)
html = driver.page_source
driver.quit()

soup = BeautifulSoup(html, "html.parser")
for enlace in soup.find_all("a"):
    print(f"Enlace: {enlace.get('href')}, texto: {enlace.get_text(strip=True)}")
