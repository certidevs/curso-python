# uv: herramientas, versiones de Python y scripts

| Fichero | Qué enseña |
|---|---|
| `ventas.py` | Un `import` sin usar, para revisarlo con `uvx ruff check` sin instalar Ruff |
| `version.py` | Qué Python elige uv en cada proyecto |
| `informe.py` | Ventas por canal con pandas, sin declarar la biblioteca |
| `diagnosticos/informe_con_dependencias.py` | El mismo script con pandas declarado en su cabecera |
| `grafico.py` | El ejercicio del final: un gráfico con las ventas por canal |
| `diagnosticos/pyproject_vulnerable.toml` | Pide una versión antigua de requests, para probar `uv audit` en una copia |

```bash
uvx ruff check 17-herramientas-profesionales/02-uv-herramientas-versiones/ventas.py
uv run python 17-herramientas-profesionales/02-uv-herramientas-versiones/version.py
uv run --no-project --python 3.13 python 17-herramientas-profesionales/02-uv-herramientas-versiones/version.py
uv run 17-herramientas-profesionales/02-uv-herramientas-versiones/diagnosticos/informe_con_dependencias.py
```

La primera orden termina con un aviso a propósito. La última prepara un entorno solo para ese script, con las bibliotecas que declara su cabecera.
