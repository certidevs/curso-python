# Chuleta del módulo 3

## Cuál usar

| Colección | Se escribe | Sirve para | No sirve para |
|---|---|---|---|
| Lista | `[1, 2, 3]` | Valores en orden, con posiciones | Buscar por nombre |
| Diccionario | `{"producto": "Mapa"}` | Datos con nombre | Acceder por posición |
| Conjunto | `{"Mapa", "Bota"}` | Contar lo distinto y comparar | Conservar el orden ni las posiciones |
| Tupla | `("Web", "Ropa")` | Valores que no cambian, y claves | Cambiar un valor suelto |

## Operaciones de lista

| Orden | Qué hace |
|---|---|
| `lista[0]`, `lista[-1]` | El primero y el último |
| `lista[1:4]` | Un trozo, sin el último |
| `len(lista)` | Cuántos hay |
| `lista.append(x)`, `lista.insert(0, x)` | Añade al final o al principio |
| `lista.remove(x)`, `lista.pop()` | Quita por valor o el último |
| `sorted(lista)`, `lista.sort()` | Lista nueva ordenada o la original ordenada |
| `lista.copy()` | Una copia de verdad: sin ella se comparte |
| `lista.index(x)` | En qué posición está; si no está, `ValueError` |

## Operaciones de diccionario

| Orden | Qué hace |
|---|---|
| `datos["producto"]` | El valor; si no existe, da `KeyError` |
| `datos.get("producto", 0)` | El valor, o el que le indiques si no está |
| `"producto" in datos` | True si la clave existe |
| `datos["nueva"] = x` | Añade o cambia una clave |
| `datos.items()` | Pares clave y valor, para recorrer |
| `max(datos, key=datos.get)` | La clave con el mayor valor |

Acumular con `get()` es el patrón que más se repite:

```python
totales[categoria] = totales.get(categoria, 0) + venta["importe"]
```

## Conjunto y tupla

| Orden | Qué hace |
|---|---|
| `conjunto.add(x)` | Añade sin repetir |
| `a & b`, `a \| b`, `a - b`, `a ^ b` | Intersección, unión, diferencia y simétrica |
| `len(conjunto)` | Cuántos hay, sin repetir |
| `sorted(conjunto)` | Para imprimirlo en orden: no tiene posiciones |
| `clave = (canal, categoria)` | Tupla como clave de diccionario |
| `canal, categoria = clave` | Se desarrolla en dos nombres |

## Comprensiones

| Caso | Cómo se escribe |
|---|---|
| Transformar cada elemento | `[f(x) for x in lista]` |
| Filtrar | `[x for x in lista if condicion]` |
| Elegir entre dos valores | `[a if condicion else b for x in lista]` |
| Un diccionario | `{x["k"]: x["v"] for x in filas}` |
| Un conjunto | `{x["ciudad"] for x in filas}` |
