from datetime import datetime

tarifas = {"Ropa": 0.21, "Calzado": 0.21}
fecha = datetime.strptime("02/06", "%d/%m")
print(fecha)
tarifas["Ropa"] = 0
