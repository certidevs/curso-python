# Acceso a MongoDB con PyMongo - parte 1

`pymongo_crud.ipynb`: inserta, filtra, proyecta, ordena, pagina, actualiza y borra documentos en MongoDB desde Python, incluyendo `find_one_and_update()`, `bulk_write()` y el error `DuplicateKeyError`.

```bash
uv run jupyter nbconvert --to notebook --execute --stdout 11-bases-de-datos/04-mongodb-pymongo-parte-1/pymongo_crud.ipynb > /dev/null
```

Necesitas un servidor MongoDB en `localhost:27017`. Con Docker, esta orden arranca uno de prueba, accesible solo desde tu ordenador:

```bash
docker run --name brujula-mongo -p 127.0.0.1:27017:27017 -d mongo:8.0
```

La parte 2 usa el mismo servidor. Al terminar las dos, `docker rm -f brujula-mongo` lo borra con sus datos.
