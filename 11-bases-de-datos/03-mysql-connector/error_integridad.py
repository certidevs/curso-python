import mysql.connector
from mysql.connector import Error

config = {
    "host": "127.0.0.1",
    "port": 13307,
    "user": "root",
    "database": "brujula",
}

with mysql.connector.connect(**config) as conexion:
    try:
        with conexion.cursor() as cursor:
            producto_id = 101
            cursor.execute(
                "INSERT INTO productos VALUES (%s, %s, %s, %s, %s, %s)",
                (producto_id, "Producto duplicado", "Accesorios", 10, 5, 1),
            )
            conexion.commit()
    except Error as error:
        conexion.rollback()
        if error.errno == 1062:
            print(f"Error gestionado: el producto {producto_id} ya existe")
        else:
            raise
