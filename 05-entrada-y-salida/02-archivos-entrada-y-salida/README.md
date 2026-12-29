# Entrada, salida y manejo de archivos

`archivos.ipynb` y `edad.py`: muestran y piden datos por consola, leen y escriben ficheros en texto y binario y guardan el resumen semanal.

```bash
uv run jupyter nbconvert --to notebook --execute --stdout 05-entrada-y-salida/02-archivos-entrada-y-salida/archivos.ipynb > /dev/null
uv run python 05-entrada-y-salida/02-archivos-entrada-y-salida/edad.py
```

`edad.py` pide entrada por teclado (`input()`). El cuaderno crea `notas.txt`, `actividad.log`, `resumen.txt` y `copia.csv` (no se suben al repositorio).
