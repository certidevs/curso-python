import requests

respuesta = requests.get(
    "https://quotes.toscrape.com/api/quotes",
    params={"page": 1},
    timeout=10,
)
respuesta.raise_for_status()
datos = respuesta.json()

print("Citas recibidas:", len(datos["quotes"]))
print("Primer autor:", datos["quotes"][0]["author"]["name"])
print("Hay más páginas:", datos["has_next"])
