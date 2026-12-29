# Chuleta de bases de datos desde Python

## DB-API (SQLite y MySQL)

| Paso | `sqlite3` | `mysql.connector` |
|---|---|---|
| Conectar | `sqlite3.connect("brujula.db", autocommit=False)` | `mysql.connector.connect(**config)` |
| En memoria | `sqlite3.connect(":memory:", autocommit=False)` | No aplica |
| Marcador posicional | `?` | `%s` |
| Marcador con nombre | `:clave` (con diccionario) | `%(clave)s` (con diccionario) |
| Ejecutar varias filas | `conexion.executemany(sql, filas)` | `cursor.executemany(sql, filas)` |
| Leer una fila / todas | `cursor.fetchone()` / `cursor.fetchall()` | `cursor.fetchone()` / `cursor.fetchall()` |
| Acceso por nombre | `conexion.row_factory = sqlite3.Row` | `conexion.cursor(dictionary=True)` |
| Filas afectadas | `cursor.rowcount` | `cursor.rowcount` |
| Último id insertado | `cursor.lastrowid` | `cursor.lastrowid` |
| Confirmar / deshacer | `conexion.commit()` / `conexion.rollback()` | `conexion.commit()` / `conexion.rollback()` |
| Comportamiento de `with` | Confirma o deshace; no cierra | Cierra la conexión; no confirma |
| Error de clave repetida | `sqlite3.IntegrityError` | `mysql.connector.Error` (`error.errno == 1062`) |

Nunca pegues valores externos con una f-string en el texto SQL: pásalos siempre como segundo argumento en una tupla.

## SQL y pandas

| Orden | Qué hace |
|---|---|
| `df.to_sql("tabla", conexion, index=False)` | Guarda un `DataFrame` como tabla SQLite |
| `pd.read_sql(sql, conexion, params=(valor,))` | Carga el resultado de una consulta parametrizada |
| `pd.read_sql(sql, conexion, parse_dates=["fecha"], chunksize=500)` | Lee filas por bloques convirtiendo fechas |
| `pd.DataFrame(documentos)` | Convierte una lista de documentos en tabla |

## PyMongo (MongoDB)

| Operación | Llamada |
|---|---|
| Conectar | `with MongoClient(uri) as client:` |
| Insertar uno / varios | `col.insert_one(doc)` / `col.insert_many(lista)` |
| Buscar uno / varios | `col.find_one(filtro)` / `col.find(filtro, proyeccion)` |
| Comparaciones | `$lt`, `$lte`, `$gt`, `$gte` |
| Ordenar y paginar | `col.find().sort("campo", -1).skip(n).limit(m)` |
| Actualizar uno / varios | `col.update_one(filtro, {"$set": ...})` / `update_many(...)` |
| Sumar o restar | `{"$inc": {"stock": -1}}` |
| Leer contadores | `resultado.matched_count`, `resultado.modified_count` |
| Actualizar y devolver | `col.find_one_and_update(filtro, cambio, return_document=ReturnDocument.AFTER)` |
| Lote de operaciones | `col.bulk_write([UpdateOne(...), DeleteOne(...)])` |
| Borrar uno / varios | `col.delete_one(filtro)` / `col.delete_many(filtro)` |
| Índice de texto | `col.create_index([("titulo", "text"), ("descripcion", "text")])` |
| Error de `_id` repetido | `pymongo.errors.DuplicateKeyError` (código `E11000`) |

## Etapas de agregación en MongoDB

| Etapa | Qué hace |
|---|---|
| `$match` | Filtra documentos (ponlo al principio para leer menos) |
| `$group` | Agrupa por `_id: "$campo"` y acumula con `$sum`, `$avg`, `$max`, `$first` |
| `$sort` | Ordena (`1` ascendente, `-1` descendente) |
| `$limit` | Deja solo los primeros documentos |
| `$facet` | Ejecuta varios pipelines en la misma consulta |

En `$group`, cada nombre de campo empieza por `$` (por ejemplo `"$categoria"`). Sin `$`, MongoDB lo trata como un texto literal.
