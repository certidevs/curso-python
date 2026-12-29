from datetime import datetime

tarifas = frozendict({"Ropa": 0.21, "Calzado": 0.21})
fecha = datetime.strptime("02/06/2026", "%d/%m/%Y")
print(fecha)
tarifas["Ropa"] = 0
