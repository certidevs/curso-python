"""Práctica 1: resume las tasas que devuelve una API.

Enunciado: completa `resumir(tasas)` para recibir una lista de diccionarios con
`date` y `rate`. Devuelve `dias`, la `media` redondeada a dos decimales y la
`ultima` tasa. Si la lista está vacía, devuelve cero días, media 0.0 y última
tasa None. No pidas datos por red: las comprobaciones usan valores escritos.

Ejecuta `uv run python 15-apis/practicas/practica_1.py` desde la raíz.
La solución está en `soluciones/practica_1_resuelta.py`."""


def resumir(tasas: list[dict]) -> dict:
    """Resume una lista de tasas sin cambiar el orden de la lista."""
    raise NotImplementedError("Completa resumir y vuelve a ejecutar la práctica")


if __name__ == "__main__":
    assert resumir([]) == {"dias": 0, "media": 0.0, "ultima": None}
    tasas = [
        {"date": "2025-06-02", "rate": 0.80},
        {"date": "2025-06-03", "rate": 0.90},
        {"date": "2025-06-04", "rate": 1.00},
    ]
    assert resumir(tasas) == {"dias": 3, "media": 0.90, "ultima": 1.00}
    assert tasas[0]["date"] == "2025-06-02"
    print("Práctica superada: resumen de tasas")
