# Una base de datos en un fichero: sqlite3

`base_de_datos.ipynb`: crea el fichero `brujula.db` a partir de `datos/productos.csv` y `datos/pedidos.csv`, consulta con marcadores y `sqlite3.Row`, comprueba el `rollback()` ante una clave repetida y vuelve a abrir el fichero.

```bash
uv run jupyter nbconvert --to notebook --execute --stdout 11-bases-de-datos/02-sqlite3/base_de_datos.ipynb > /dev/null
```

Al ejecutarlo aparece `brujula.db` en la carpeta desde la que lo lances; puedes borrarlo cuando termines.
