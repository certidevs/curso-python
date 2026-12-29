from typing import Protocol


class FuenteProductos(Protocol):
    def precio(self, codigo: str) -> float: ...


class CatalogoTexto:
    def precio(self, codigo: str) -> str:
        return "12,50"


def total(fuente: FuenteProductos, codigos: list[str]) -> float:
    return sum(fuente.precio(codigo) for codigo in codigos)


# En la lección esta llamada falla con TypeError; aquí se captura el error.
try:
    print(total(CatalogoTexto(), ["TAZA-01"]))
except TypeError as error:
    print(f"{type(error).__name__}: {error}")
