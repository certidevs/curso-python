import mysql.connector

config = {
    "host": "127.0.0.1",
    "port": 13307,
    "user": "root",
    "password": "",
    "database": "brujula",
    "connection_timeout": 5,
}

categoria = "Calzado"
precio_minimo = 100

with mysql.connector.connect(**config) as conexion:
    with conexion.cursor() as cursor:
        cursor.execute(
            "SELECT producto, precio FROM productos "
            "WHERE categoria = %s AND precio >= %s ORDER BY precio LIMIT 4",
            (categoria, precio_minimo),
        )
        for producto, precio in cursor:
            print(f"{producto}: {precio:.2f} €")
