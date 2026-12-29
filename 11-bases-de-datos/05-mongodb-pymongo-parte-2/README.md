# Acceso a MongoDB con PyMongo - parte 2

Dos ficheros que cargan las ventas de `datos/ventas.csv` y un catálogo de libros en MongoDB para agrupar con `aggregate()`, `$facet` y buscar por texto.

```bash
uv run python 11-bases-de-datos/05-mongodb-pymongo-parte-2/preparar_datos.py
uv run jupyter nbconvert --to notebook --execute --stdout 11-bases-de-datos/05-mongodb-pymongo-parte-2/pymongo_agregaciones.ipynb > /dev/null
```

Necesitas el servidor MongoDB de la parte 1 en `localhost:27017`. Si no lo tienes en marcha:

```bash
docker run --name brujula-mongo -p 127.0.0.1:27017:27017 -d mongo:8.0
```

**Cuidado:** `preparar_datos.py` borra las bases `biblioteca` y `tienda` antes de volver a crearlas. Usa un servidor de prueba, no uno con datos tuyos.
