import requests
from bs4 import BeautifulSoup

URL = "https://quotes.toscrape.com/js/"

respuesta = requests.get(URL, timeout=10)
soup = BeautifulSoup(respuesta.text, "html.parser")

print("Citas en el HTML descargado:", len(soup.select("div.quote")))
