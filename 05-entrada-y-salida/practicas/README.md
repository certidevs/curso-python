# Prácticas del módulo 5

Dos prácticas nuevas sobre contextos, escritura segura, flujos estándar y compresión.

| Práctica | Nivel | Qué repasa |
|---|---|---|
| `practica_1.py` | Inicial | `with`, `suppress()` y escritura atómica con `tempfile.NamedTemporaryFile` + `replace()` |
| `practica_2.py` | Integradora | `zipfile`, `PurePosixPath`, `gzip` y captura con `contextlib.redirect_stdout` |

El enunciado está al principio de cada fichero y las comprobaciones al final. Rellena las funciones donde aparece `raise NotImplementedError` y ejecuta desde la raíz del repositorio:

```bash
uv run python 05-entrada-y-salida/practicas/practica_1.py
uv run python 05-entrada-y-salida/practicas/practica_2.py
```

Las soluciones están en `soluciones/`.
