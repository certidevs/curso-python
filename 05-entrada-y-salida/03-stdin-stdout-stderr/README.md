# Entrada y salida avanzada

Scripts de flujos estándar (`stdin`, `stdout`, `stderr`), tuberías JSON, detección de terminal con `isatty()` y captura con `redirect_stdout`.

```bash
cut -d, -f10 datos/ventas_semana.csv | uv run python 05-entrada-y-salida/03-stdin-stdout-stderr/media.py
uv run python 05-entrada-y-salida/03-stdin-stdout-stderr/contar.py
cat 05-entrada-y-salida/03-stdin-stdout-stderr/datos.json | uv run python 05-entrada-y-salida/03-stdin-stdout-stderr/procesar.py
uv run python 05-entrada-y-salida/03-stdin-stdout-stderr/color.py
uv run python 05-entrada-y-salida/03-stdin-stdout-stderr/capturar.py
```

`media.py` y `procesar.py` esperan datos por `stdin` mediante una tubería.
