# Módulo 16. El informe reproducible

El salto a NumPy y pandas, el control de versiones con Git y cómo comprobar lo que escribe un asistente de IA.

| Lección | Carpeta | Orden para ejecutar |
|---|---|---|
| De listas a NumPy y pandas | [`01-analisis-numpy-pandas`](01-analisis-numpy-pandas/) | `uv run jupyter nbconvert --to notebook --execute --stdout 16-informe-reproducible/01-analisis-numpy-pandas/numpy_pandas.ipynb > /dev/null` |
| Guardar versiones con Git en VS Code | [`02-analisis-git-vscode`](02-analisis-git-vscode/) | `uv run python 16-informe-reproducible/02-analisis-git-vscode/informe.py` |
| Pedir código a una IA y comprobarlo | [`03-analisis-asistente-ia`](03-analisis-asistente-ia/) | `uv run jupyter nbconvert --to notebook --execute --stdout 16-informe-reproducible/03-analisis-asistente-ia/asistente_ia.ipynb > /dev/null` |

Los dos cuadernos y el script usan `datos/ventas_semana.csv` y `datos/ventas.csv`, que se descargan con `uv run python datos/descargar.py`.

El proyecto del curso (el informe de ventas) no está en esta carpeta: es un reto evaluable y se trabaja en el campus.

Extras de este módulo:

- [`chuleta.md`](chuleta.md): tabla rápida de NumPy y pandas.
- [`practicas/`](practicas/): dos prácticas nuevas para rellenar, con sus soluciones en `practicas/soluciones/`.
- [`plantillas/`](plantillas/): el esqueleto de un informe reproducible en [`plantillas/informe_semana.py`](plantillas/informe_semana.py).
