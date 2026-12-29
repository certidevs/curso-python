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
            "INSERT INTO productos (producto, categoria, precio, coste, stock) "
            "VALUES (%s, %s, %s, %s, %s)",
            ("Linterna Sierra", "Accesorios", 19.90, 9.50, 8),
        )
        producto_id = cursor.lastrowid
        conexion.commit()

with mysql.connector.connect(**config) as conexion:
    with conexion.cursor() as cursor:
        cursor.execute(
            "SELECT producto, stock FROM productos WHERE producto_id = %s",
            (producto_id,),
        )
        producto, stock = cursor.fetchone()
        print(f"Confirmación: {producto} (ID {producto_id}), stock {stock}")
