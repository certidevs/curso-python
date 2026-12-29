import mysql.connector

config = {
    "host": "127.0.0.1",
    "port": 13307,
    "user": "root",
    "database": "brujula",
}

with mysql.connector.connect(**config) as conexion:
    with conexion.cursor() as cursor:
        cursor.execute("SELECT VERSION(), DATABASE()")
        version, base = cursor.fetchone()
        print(f"Conexión activa: {base} con MySQL {version}")
