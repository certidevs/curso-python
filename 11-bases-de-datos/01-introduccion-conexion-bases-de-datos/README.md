# Visión general: bases de datos desde Python

`consultas.ipynb`: carga `datos/clientes.csv` y `datos/productos.csv` en SQLite en memoria, compara una búsqueda segura frente a la inyección SQL, prueba transacciones con `commit()` y `rollback()`, usa `pd.read_sql()` y convierte documentos en `DataFrame`.

```bash
uv run jupyter nbconvert --to notebook --execute --stdout 11-bases-de-datos/01-introduccion-conexion-bases-de-datos/consultas.ipynb > /dev/null
```

El bloque de MySQL aparece en una celda de texto porque requiere un servidor en marcha y variables de entorno.
