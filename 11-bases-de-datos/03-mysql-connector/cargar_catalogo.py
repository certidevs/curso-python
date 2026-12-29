import mysql.connector

config = {
    "host": "127.0.0.1",
    "port": 13307,
    "user": "root",
    "database": "brujula",
}

productos = [
    (101, "Mochila Sierra", "Mochilas", 129.90, 45.00, 12),
    (102, "Botas Aneto", "Calzado", 129.90, 70.00, 9),
    (103, "Botas Tena", "Calzado", 149.90, 78.50, 7),
    (116, "Guantes Trek", "Accesorios", 24.90, 11.00, 15),
    (120, "Botas glaciar", "Calzado", 189.90, 95.00, 4),
    (125, "Zapatillas trail", "Calzado", 110.00, 52.00, 11),
    (132, "Mochila Expedición", "Mochilas", 159.90, 82.00, 5),
    (134, "Gorra Brújula", "Accesorios", 14.90, 6.00, 20),
    (135, "Linterna mini", "Accesorios", 29.90, 13.00, 8),
    (136, "Cuchara plegable", "Accesorios", 9.90, 3.50, 0),
]

with mysql.connector.connect(**config) as conexion:
    with conexion.cursor() as cursor:
        cursor.execute("DROP TABLE IF EXISTS productos")
        cursor.execute(
            """
            CREATE TABLE productos (
                producto_id INT AUTO_INCREMENT PRIMARY KEY,
                producto VARCHAR(120) NOT NULL,
                categoria VARCHAR(40) NOT NULL,
                precio DECIMAL(8, 2) NOT NULL,
                coste DECIMAL(8, 2) NOT NULL,
                stock INT NOT NULL DEFAULT 0
            )
            """
        )
        cursor.executemany(
            "INSERT INTO productos VALUES (%s, %s, %s, %s, %s, %s)", productos
        )
        conexion.commit()
        print(f"Catálogo cargado: {cursor.rowcount} productos")
