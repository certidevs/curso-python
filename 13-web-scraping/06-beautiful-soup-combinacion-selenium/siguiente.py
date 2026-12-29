from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

opciones = Options()
opciones.add_argument("--headless=new")
driver = webdriver.Chrome(options=opciones)
espera = WebDriverWait(driver, 10)

driver.get("https://quotes.toscrape.com/js/")
autor = (By.CSS_SELECTOR, "div.quote small.author")
primero = espera.until(EC.presence_of_element_located(autor))
print("Página 1:", primero.text)

driver.find_element(By.CSS_SELECTOR, "li.next a").click()
espera.until(EC.staleness_of(primero))  # la página anterior ya no está
segundo = espera.until(EC.presence_of_element_located(autor))
print("Página 2:", segundo.text)

driver.quit()
