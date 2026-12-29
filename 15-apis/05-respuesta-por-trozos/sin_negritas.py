from collections.abc import Iterable, Iterator

def sin_negritas(trozos: Iterable[str]) -> Iterator[str]:
    """Entrega los mismos trozos sin los asteriscos."""
    for trozo in trozos:
        yield trozo.replace("*", "")

for trozo in sin_negritas(["Tu **pedido** ", "llega **hoy**."]):
    print(trozo, end="", flush=True)
print()
