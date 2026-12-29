import requests

URL = "https://api.frankfurter.dev/v2/rates"
PARAMS = {"from": "2025-06-02", "to": "2025-06-08", "base": "EUR",
          "quotes": "GBP", "providers": "ecb"}
respuesta = requests.get(URL, params=PARAMS, timeout=10)
print(respuesta.status_code)
print(respuesta.url)

tasas = respuesta.json()
for tasa in tasas:
    print(tasa["date"], tasa["rate"])

por_dia = {tasa["date"]: tasa["rate"] for tasa in tasas}
print("2025-06-07" in por_dia, "2025-06-08" in por_dia)

from datetime import date, timedelta

tasa_del_dia = None
for i in range(7):
    dia = (date(2025, 6, 2) + timedelta(days=i)).isoformat()
    tasa_del_dia = por_dia.get(dia, tasa_del_dia)
    print(dia, round(1000 / tasa_del_dia, 2), "€")

respuesta = requests.get(URL, params={"base": "EUR", "quotes": "XYZ"}, timeout=10)
try:
    respuesta.raise_for_status()
except requests.exceptions.HTTPError:
    print("Error", respuesta.status_code, respuesta.reason)

print(respuesta.json()["message"])

import json
from pathlib import Path

ruta = Path("tasas_gbp.json")
if not ruta.exists():
    respuesta = requests.get(URL, params=PARAMS, timeout=10)
    respuesta.raise_for_status()
    with open(ruta, "w", encoding="utf-8") as fichero:
        json.dump(respuesta.json(), fichero, indent=2)

with open(ruta, encoding="utf-8") as fichero:
    tasas = json.load(fichero)
print(len(tasas), "tasas guardadas")
