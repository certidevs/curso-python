# Del modelo al esquema JSON

Genera esquemas JSON desde modelos de Pydantic, valida modelos anidados y distingue un campo que admite `None` de uno que se puede omitir.

Desde la raíz del repositorio:

```bash
uv run python 10-tipos/05-pydantic-esquemas/esquema.py
uv run python 10-tipos/05-pydantic-esquemas/parte_de_hoy.py
uv run python 10-tipos/05-pydantic-esquemas/ver_ficha.py
uv run python 10-tipos/05-pydantic-esquemas/contacto.py
```

`parte_de_hoy.py` y `contacto.py` capturan `ValidationError` para mostrar la ruta y el motivo del fallo.
