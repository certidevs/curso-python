# Ruff, análisis estático y formato de Python

Dos ficheros en `demo/src/demo/` con avisos de Ruff y problemas de formato intencionados: `app.py` (devuelve `acumulado` sin aplicar el IVA) y `formato.py`.

Desde la raíz del repositorio:

```bash
uv run ruff check --output-format concise 07-entornos-y-dependencias/07-ruff/demo/src/demo/app.py
uv run ruff format --diff 07-entornos-y-dependencias/07-ruff/demo/src/demo/formato.py
uv run ruff rule F401
```

Revisa siempre `--diff` antes de aplicar `--fix --unsafe-fixes`: en `app.py`, borrar `resultado` deja el cálculo sin IVA.
