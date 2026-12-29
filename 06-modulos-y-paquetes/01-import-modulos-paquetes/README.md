# Importar módulos y paquetes

Reutiliza `indicadores.py` y `aviso.py` desde el cuaderno `modulo.ipynb` y mira con `mediana_error.py` qué fichero carga Python cuando importas `statistics`.

```bash
uv run python 06-modulos-y-paquetes/01-import-modulos-paquetes/indicadores.py
uv run python 06-modulos-y-paquetes/01-import-modulos-paquetes/mediana_error.py
uv run jupyter nbconvert --to notebook --execute --stdout 06-modulos-y-paquetes/01-import-modulos-paquetes/modulo.ipynb > /dev/null
```

`mediana_error.py` funciona mientras no haya otro `statistics.py` a su lado. Para ver el error de la lección, crea en su carpeta un `statistics.py` con la línea `NOMBRE = "local"`, repite la orden y bórralo después.
