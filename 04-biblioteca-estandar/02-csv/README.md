# Leer y escribir CSV

`leer_csv.ipynb`: abre `datos/exportacion_pedidos.csv`, gestiona el separador `;` y la marca BOM, convierte importes y escribe `importes.csv` y `muestra.csv`.

```bash
uv run jupyter nbconvert --to notebook --execute --stdout 04-biblioteca-estandar/02-csv/leer_csv.ipynb > /dev/null
```

Al ejecutarlo crea `importes.csv` y `muestra.csv` en esta carpeta (no se suben al repositorio).
