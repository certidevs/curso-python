from bs4 import BeautifulSoup
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

opciones = Options()
opciones.add_argument("--headless=new")  # Chrome sin ventana

driver = webdriver.Chrome(options=opciones)
driver.get("https://quotes.toscrape.com/js/")
WebDriverWait(driver, 10).until(
    EC.presence_of_element_located((By.CSS_SELECTOR, "div.quote"))
)
html_renderizado = driver.page_source
driver.quit()

soup = BeautifulSoup(html_renderizado, "html.parser")
citas = soup.select("div.quote")
print("Citas en el HTML renderizado:", len(citas))
for cita in citas[:3]:
    print("-", cita.select_one("small.author").text)
