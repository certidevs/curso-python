"""Lectura de las ventas de Brújula."""

import csv


def leer_ventas(ruta="datos/ventas_semana.csv"):
    """Devuelve las líneas de venta como una lista de diccionarios."""
    with open(ruta, encoding="utf-8", newline="") as fichero:
        return list(csv.DictReader(fichero))
