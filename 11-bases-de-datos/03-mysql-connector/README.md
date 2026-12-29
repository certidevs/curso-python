# Acceso a MySQL con MySQL Connector

Siete scripts que trabajan contra un servidor MySQL local en `127.0.0.1:13307` y la base de datos `brujula`:

| Script | Qué hace | Orden |
|---|---|---|
| `cargar_catalogo.py` | Crea la tabla `productos` y carga diez artículos | `uv run python 11-bases-de-datos/03-mysql-connector/cargar_catalogo.py` |
| `conexion.py` | Abre la conexión e imprime la versión y la base | `uv run python 11-bases-de-datos/03-mysql-connector/conexion.py` |
| `consulta_parametrizada.py` | Filtra calzado por precio con `%s` | `uv run python 11-bases-de-datos/03-mysql-connector/consulta_parametrizada.py` |
| `insertar_producto.py` | Inserta un producto, hace `commit()` y lo lee desde otra conexión | `uv run python 11-bases-de-datos/03-mysql-connector/insertar_producto.py` |
| `sin_commit.py` | Demuestra que un `UPDATE` sin `commit()` se pierde al cerrar | `uv run python 11-bases-de-datos/03-mysql-connector/sin_commit.py` |
| `actualizar_precio.py` | Actualiza el precio de un producto y muestra `rowcount` | `uv run python 11-bases-de-datos/03-mysql-connector/actualizar_precio.py` |
| `error_integridad.py` | Captura la clave duplicada (`errno == 1062`) y deshace con `rollback()` | `uv run python 11-bases-de-datos/03-mysql-connector/error_integridad.py` |

Necesitas un servidor MySQL en marcha. Con Docker, esta orden arranca uno de prueba, sin contraseña y accesible solo desde tu ordenador:

```bash
docker run --name brujula-mysql -e MYSQL_ALLOW_EMPTY_PASSWORD=yes -e MYSQL_DATABASE=brujula -p 127.0.0.1:13307:3306 -d mysql:lts
```

La primera vez tarda alrededor de un minuto en aceptar conexiones. Ejecuta primero `cargar_catalogo.py`. Al terminar, `docker rm -f brujula-mysql` lo borra con sus datos.
