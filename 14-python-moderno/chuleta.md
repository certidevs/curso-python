# Chuleta del módulo 14

## Asignación dentro de una expresión

| Sintaxis | Para qué sirve |
|---|---|
| `if coincidencia := patron.search(texto):` | Guarda la coincidencia y comprueba a la vez que existe |
| `while trozo := fichero.read(tamano):` | Lee por bloques hasta llegar al final |
| `[... if (total := calcular(fila)) > limite]` | Calcula una vez y usa el valor en el filtro |
| `(n := len(filas)) > 10` | Los paréntesis hacen que se asigne antes de comparar |
| `n := len(filas)` como sentencia suelta | Provoca `SyntaxError`; usa una asignación normal |

## Patrones estructurales

| Patrón | Ejemplo | Qué hace |
|---|---|---|
| Valor literal | `case {"tipo": "pedido"}:` | Exige una clave y un valor exactos |
| Captura | `case {"id": pid}:` | Guarda el valor de la clave |
| Alternativa | `"enviado" \| "entregado"` | Acepta cualquiera de las opciones |
| Secuencia | `[primero, *resto]` | Separa el primer elemento del resto |
| Clase | `Aviso(pedido_id=pid)` | Comprueba la clase y extrae atributos |
| Guarda | `if Decimal(importe) >= 100` | Añade una condición después del patrón |
| Comodín | `case _:` | Recibe cualquier forma restante |

## Concurrencia

| Herramienta | Cuándo usarla |
|---|---|
| `async def`, `await`, `asyncio.run()` | Coordinar esperas en un bucle de eventos |
| `asyncio.TaskGroup` | Lanzar varias corrutinas y recoger sus resultados |
| `except* ValueError` | Recoger errores dentro de un `ExceptionGroup` |
| `asyncio.timeout(1)` | Limitar una espera |
| `asyncio.to_thread()` | Apartar una función síncrona bloqueante |
| `ThreadPoolExecutor` | Esperar con una biblioteca síncrona |
| `ProcessPoolExecutor` | Repartir cálculos largos entre procesos |
| `if __name__ == "__main__":` | Proteger el arranque de procesos |

## Novedades de Python 3.14 y 3.15

| Sintaxis | Versión | Para qué sirve |
|---|---|---|
| `def siguiente(self) -> Pedido:` | 3.14 | Una clase se nombra a sí misma sin comillas |
| `origen.copy(destino)` y `origen.move(destino)` | 3.14 | Copia y mueve ficheros con `Path`, sin `shutil` |
| `date.strptime(texto, "%d/%m/%Y")` | 3.14 | Lee una fecha sin pasar por `datetime` |
| `except ValueError, TypeError:` | 3.14 | Captura dos tipos sin paréntesis, si no usas `as` |
| `t"<p>{nombre}</p>"` | 3.14 | Guarda por separado el texto y los valores para revisarlos |
| `python -m json fichero.json` | 3.14 | Imprime un JSON con sangría |
| `lazy import pandas` | 3.15 | Carga el módulo la primera vez que se usa |
| `frozendict({"Ropa": 0.21})` | 3.15 | Un diccionario que no admite cambios |
| `SIN_DATO = sentinel("SIN_DATO")` | 3.15 | Distingue lo que no se ha pasado de `None` |
| `[*semana for semana in semanas]` | 3.15 | Junta varias listas en una |

## Cambiar de versión

| Orden o cambio | Para qué sirve |
|---|---|
| `uv run --isolated --python 3.15 python informe.py` | Prueba un programa con otra versión que admite tu proyecto, sin tocar su entorno |
| `uv run --no-project --python 3.14 python informe.py` | Lo prueba con cualquier versión, sin las bibliotecas del proyecto |
| `requires-python = ">=3.15"` | Declara la versión mínima en `pyproject.toml` |
| `asyncio.run(main())` | Sustituye a `asyncio.get_event_loop()`, que da `RuntimeError` desde la 3.14 |
| `strptime("02/06/2026", "%d/%m/%Y")` | Pon siempre el año: sin él, la 3.15 da `ValueError` |
| `return` fuera de `finally` | Dentro esconde los errores, y desde la 3.14 Python avisa |
