# Crear módulos y paquetes

Reparte un programa de ventas en el paquete `tienda/`: `datos.py` lee el CSV, `reglas.py` ordena y filtra, y `__main__.py` enseña la tabla con Rich. `resumen.py`, `interfaz.py` y `taller.py` lo usan desde fuera.

Desde la raíz del repositorio:

```bash
PYTHONPATH=06-modulos-y-paquetes/02-crear-modulos-paquetes uv run python -m tienda
uv run python 06-modulos-y-paquetes/02-crear-modulos-paquetes/resumen.py
uv run python 06-modulos-y-paquetes/02-crear-modulos-paquetes/interfaz.py
uv run python 06-modulos-y-paquetes/02-crear-modulos-paquetes/taller.py
```

En PowerShell, la primera orden es `$env:PYTHONPATH="06-modulos-y-paquetes/02-crear-modulos-paquetes"; uv run python -m tienda`.

`tienda/reglas.py` ya trae resuelta la función `por_categoria`, que en la lección escribes tú.
