# Pydantic para validación de datos

Valida `datos/formulario.jsonl` con `Envio`, traduce errores en español y prueba serialización y validadores propios.

Desde la raíz del repositorio:

```bash
uv run python 10-tipos/04-pydantic/uno.py
uv run python 10-tipos/04-pydantic/revisar.py
uv run python 10-tipos/04-pydantic/vuelta.py
uv run python 10-tipos/04-pydantic/devolucion.py
uv run python 10-tipos/04-pydantic/linea.py
```

En `uno.py`, `devolucion.py` y `linea.py`, el último caso que falla a propósito se captura con `try` y `except` para imprimir el motivo y terminar limpio.
