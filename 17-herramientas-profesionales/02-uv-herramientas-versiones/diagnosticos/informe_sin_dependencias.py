import pandas as pd

ventas = pd.read_csv("datos/ventas_semana.csv", encoding="utf-8")
por_canal = ventas.groupby("canal")["importe"].sum()
print(por_canal)
