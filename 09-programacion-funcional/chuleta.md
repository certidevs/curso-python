# Chuleta de programación funcional

| Necesidad | Sintaxis | Detalle |
|---|---|---|
| Función pura | `return [{**fila, "importe": nuevo} for fila in filas]` | No cambia la entrada |
| Función anónima | `lambda fila: Decimal(fila["importe"])` | Una sola expresión |
| Transformar | `list(map(funcion, iterable))` | `map` devuelve un iterador |
| Filtrar | `list(filter(condicion, iterable))` | `filter(None, datos)` también quita ceros |
| Reducir | `reduce(operacion, iterable, inicial)` | El inicial evita errores con datos vacíos |
| Acumulados | `list(accumulate(valores))` | Conserva cada subtotal |
| Emparejar | `zip(a, b, strict=True)` | Detecta longitudes distintas |
| Numerar | `enumerate(valores, start=1)` | Empieza en el número indicado |
| Ordenar sin mutar | `sorted(valores, key=funcion, reverse=True)` | Devuelve una lista nueva |
| Ordenar en el sitio | `valores.sort()` | Modifica la lista y devuelve `None` |
| Recorrer al revés | `list(reversed(valores))` | No modifica la secuencia |
| Generador | `def leer(): yield fila` | Produce valores bajo demanda |
| Lotes | `itertools.batched(iterable, tamaño)` | El último lote puede ser incompleto |
| Decorador | `@wraps(funcion)` sobre la envoltura | Conserva nombre y documentación |
| Argumentos fijados | `partial(funcion, nombre=valor)` | Devuelve un objeto invocable |
| Hueco posicional | `partial(funcion, Placeholder, valor)` | Reserva una posición |
| Componer | `encadenar(primer_paso, siguiente_paso)` | Cada salida entra en el siguiente paso |
