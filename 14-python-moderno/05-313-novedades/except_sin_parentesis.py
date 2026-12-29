def unidades_de(texto: str | None) -> int:
    try:
        return int(texto)
    except ValueError, TypeError:
        return 0


print("Unidades:", unidades_de("3"), unidades_de("tres"), unidades_de(None))
