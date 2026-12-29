"""Comprueba que el entorno está instalado: lee las ventas de la semana y cuenta sus filas.

Desde la raíz del repositorio:

    uv run python 01-introduccion/03-instalar-herramientas/probar_entorno.py"""


import pandas as pd

ventas = pd.read_csv("datos/ventas_semana.csv")
print(len(ventas))
