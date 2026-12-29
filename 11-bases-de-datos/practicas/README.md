# Prácticas del módulo 11

Dos prácticas nuevas que funcionan en local con SQLite en memoria y pandas, sin servidor externo:

| Práctica | Qué resuelve |
|---|---|
| `practica_1.py` | Crear una tabla `productos` en SQLite desde `datos/productos.csv`, consultar con marcadores `?` y leer filas por nombre con `sqlite3.Row` |
| `practica_2.py` | Proteger una búsqueda contra inyección SQL, registrar pedidos en una transacción con `rollback()` ante errores, leer resultados con `pd.read_sql()` y cruzarlos con documentos estilo MongoDB |

El enunciado está al principio de cada fichero y las comprobaciones, al final. Rellena las funciones donde pone `raise NotImplementedError` y ejecuta:

```bash
uv run python 11-bases-de-datos/practicas/practica_1.py
uv run python 11-bases-de-datos/practicas/practica_2.py
```

Las soluciones están en `soluciones/`.
