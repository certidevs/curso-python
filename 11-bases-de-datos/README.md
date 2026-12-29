# Módulo 11. Acceso a bases de datos

Conexión a bases de datos SQL y documentales desde Python: SQLite, MySQL y MongoDB.

| Lección | Carpeta | Orden para ejecutar |
|---|---|---|
| Visión general: bases de datos desde Python | [`01-introduccion-conexion-bases-de-datos`](01-introduccion-conexion-bases-de-datos/) | `uv run jupyter nbconvert --to notebook --execute --stdout 11-bases-de-datos/01-introduccion-conexion-bases-de-datos/consultas.ipynb > /dev/null` |
| Una base de datos en un fichero: sqlite3 | [`02-sqlite3`](02-sqlite3/) | `uv run jupyter nbconvert --to notebook --execute --stdout 11-bases-de-datos/02-sqlite3/base_de_datos.ipynb > /dev/null` |
| Acceso a MySQL con MySQL Connector | [`03-mysql-connector`](03-mysql-connector/) | `uv run python 11-bases-de-datos/03-mysql-connector/conexion.py` (requiere MySQL) |
| Acceso a MongoDB con PyMongo - parte 1 | [`04-mongodb-pymongo-parte-1`](04-mongodb-pymongo-parte-1/) | `uv run jupyter nbconvert --to notebook --execute --stdout 11-bases-de-datos/04-mongodb-pymongo-parte-1/pymongo_crud.ipynb > /dev/null` (requiere MongoDB) |
| Acceso a MongoDB con PyMongo - parte 2 | [`05-mongodb-pymongo-parte-2`](05-mongodb-pymongo-parte-2/) | `uv run python 11-bases-de-datos/05-mongodb-pymongo-parte-2/preparar_datos.py` (requiere MongoDB) |

Las lecciones de SQLite y PyMongo parte 2 usan los CSV de `datos/`, que se descargan con `uv run python datos/descargar.py`.

Extras de este módulo:

- [`chuleta.md`](chuleta.md): tabla rápida de SQLite, MySQL Connector, PyMongo y `read_sql`.
- [`practicas/`](practicas/): dos prácticas nuevas que funcionan sin servidor externo, con sus soluciones en `practicas/soluciones/`.
- [`plantillas/`](plantillas/): un almacén SQLite reutilizable con transacciones y consultas parametrizadas.
