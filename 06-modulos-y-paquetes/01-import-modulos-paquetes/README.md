# Importar módulos y paquetes

Reutiliza `indicadores.py` y `aviso.py` desde el cuaderno `modulo.ipynb`, y ejecuta el paquete `tienda` con `python -m`.

```bash
uv run python 06-modulos-y-paquetes/01-import-modulos-paquetes/indicadores.py
PYTHONPATH=06-modulos-y-paquetes/01-import-modulos-paquetes uv run python -m tienda.aplicacion
uv run jupyter nbconvert --to notebook --execute --stdout 06-modulos-y-paquetes/01-import-modulos-paquetes/modulo.ipynb > /dev/null
```

Si ejecutas `tienda/aplicacion.py` como fichero suelto, falla a propósito con `ModuleNotFoundError`.
