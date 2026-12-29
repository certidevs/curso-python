import mysql.connector

config = {
    "host": "127.0.0.1",
    "port": 13307,
    "user": "root",
    "database": "brujula",
}

with mysql.connector.connect(**config) as conexion:
    with conexion.cursor() as cursor:
        cursor.execute("UPDATE productos SET stock = 0 WHERE producto_id = 125")
        print(f"Filas cambiadas: {cursor.rowcount}")

with mysql.connector.connect(**config) as conexion:
    with conexion.cursor() as cursor:
        cursor.execute("SELECT stock FROM productos WHERE producto_id = 125")
        print(f"Stock de las zapatillas: {cursor.fetchone()[0]}")
