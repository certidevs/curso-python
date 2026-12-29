# Módulo sys

Scripts que leen argumentos con `sys.argv`, avisan por `sys.stderr`, salen con un código con `sys.exit()` y comprueban `sys.version_info`.

```bash
uv run python 04-biblioteca-estandar/13-modulo-sys/ver_datos.py datos/ventas_semana.csv Web
uv run python 04-biblioteca-estandar/13-modulo-sys/suma.py datos/ventas_semana.csv
uv run python 04-biblioteca-estandar/13-modulo-sys/resumen.py datos/ventas_semana.csv
uv run python 04-biblioteca-estandar/13-modulo-sys/version.py
```

`suma.py` y `resumen.py` necesitan la ruta del fichero CSV como argumento.
