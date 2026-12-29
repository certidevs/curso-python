# Plantillas del módulo 11

Pieza lista para copiar a un proyecto propio que use SQLite:

- [`almacen_sqlite.py`](almacen_sqlite.py): clase pequeña con `row_factory = sqlite3.Row`, claves foráneas activadas, consultas parametrizadas, transacción con `commit()` o `rollback()` automático y cierre limpio con `with`.

Ejecuta sus autocomprobaciones con:

```bash
uv run python 11-bases-de-datos/plantillas/almacen_sqlite.py
```
