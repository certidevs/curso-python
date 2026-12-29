# Novedades de Python 3.14

`novedades_314.ipynb` reúne las celdas de la lección: una clase que se nombra a sí misma, `Path.copy()` y `Path.move()`, las t-strings, `except*` y `tomllib`. Los programas se prueban uno a uno con la versión que quieras. Este repositorio pide la 3.15, así que con `--no-project` la orden no lo tiene en cuenta:

```bash
uv run --no-project --python 3.14 python 14-python-moderno/05-313-novedades/informe.py
uv run jupyter nbconvert --to notebook --execute --stdout 14-python-moderno/05-313-novedades/novedades_314.ipynb > /dev/null
```

| Programa | Qué enseña |
|---|---|
| `informe.py` | El informe de la semana, para comprobar que responde igual con otra versión |
| `informe_314.py` | El mismo informe con una t-string |
| `except_sin_parentesis.py` | Un `except` con dos tipos y sin paréntesis |
| `finalmente.py` | Un `return` dentro de `finally` esconde el error; Python avisa con `SyntaxWarning` |
| `bucle.py` y `bucle_corregido.py` | `asyncio.get_event_loop()` termina con `RuntimeError`; `asyncio.run()` lo arregla |
| `etiqueta.py` | Con `--no-project --python 3.13`, una t-string da `SyntaxError` |

`uv run python -m json 14-python-moderno/05-313-novedades/resumen.json` imprime el resumen con sangría.
