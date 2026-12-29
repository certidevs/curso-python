# Módulo os

`lanzar.ipynb` ejecuta `resumen.py` con `subprocess.run()`, recoge salida y errores y le pasa una variable de entorno mediante `os.environ`.

```bash
uv run jupyter nbconvert --to notebook --execute --stdout 04-biblioteca-estandar/14-os/lanzar.ipynb > /dev/null
uv run python 04-biblioteca-estandar/14-os/resumen.py datos/ventas_semana.csv
```

`resumen.py` necesita la ruta del fichero CSV como argumento.
