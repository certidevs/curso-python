"""Genera el gráfico de ventas por canal a partir de datos/ventas_semana.csv."""

from pathlib import Path

import pandas as pd

ventas = pd.read_csv(Path("datos") / "ventas_semana.csv")
por_canal = ventas.groupby("canal")["importe"].sum()

import matplotlib.pyplot as plt

por_canal.plot(kind="bar")
plt.tight_layout()
plt.savefig("grafico.png")
