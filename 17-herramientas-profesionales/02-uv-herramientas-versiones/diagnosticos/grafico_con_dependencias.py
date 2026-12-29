# /// script
# requires-python = ">=3.15"
# dependencies = [
#     "matplotlib>=3.11.2",
#     "pandas>=3.1.2",
# ]
# ///
"""Genera el gráfico de ventas por canal a partir de datos/ventas_semana.csv."""

from pathlib import Path

import pandas as pd

ventas = pd.read_csv(Path("datos") / "ventas_semana.csv")
por_canal = ventas.groupby("canal")["importe"].sum()

import matplotlib.pyplot as plt

por_canal.plot(kind="bar")
plt.tight_layout()
plt.savefig("grafico.png")
