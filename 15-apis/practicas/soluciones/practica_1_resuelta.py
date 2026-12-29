"""Solución de la práctica 1: resumen de tasas."""


def resumir(tasas: list[dict]) -> dict:
    """Resume una lista de tasas sin cambiar el orden de la lista."""
    if not tasas:
        return {"dias": 0, "media": 0.0, "ultima": None}
    media = round(sum(tasa["rate"] for tasa in tasas) / len(tasas), 2)
    return {"dias": len(tasas), "media": media, "ultima": tasas[-1]["rate"]}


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
