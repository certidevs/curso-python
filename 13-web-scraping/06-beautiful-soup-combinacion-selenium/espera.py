from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

opciones = Options()
opciones.add_argument("--headless=new")
driver = webdriver.Chrome(options=opciones)

driver.get("https://quotes.toscrape.com/js-delayed/")
print("Nada más cargar:", len(driver.find_elements(By.CSS_SELECTOR, "div.quote")))

espera = WebDriverWait(driver, 20)  # como mucho 20 segundos
espera.until(EC.presence_of_element_located((By.CSS_SELECTOR, "div.quote")))
print("Tras la espera:", len(driver.find_elements(By.CSS_SELECTOR, "div.quote")))

driver.quit()
