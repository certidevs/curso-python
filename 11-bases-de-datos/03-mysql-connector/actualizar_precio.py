import mysql.connector

config = {
    "host": "127.0.0.1",
    "port": 13307,
    "user": "root",
    "password": "",
    "database": "brujula",
    "connection_timeout": 5,
}

with mysql.connector.connect(**config) as conexion:
    with conexion.cursor() as cursor:
        cursor.execute(
            "UPDATE productos SET precio = %s WHERE producto_id = %s",
            (134.90, 101),
        )
        conexion.commit()
        print(f"Productos actualizados: {cursor.rowcount}")
