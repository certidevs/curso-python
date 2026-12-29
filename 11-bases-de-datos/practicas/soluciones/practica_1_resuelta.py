"""Solución de la práctica 1: catálogo de Brújula en SQLite.

uv run python 11-bases-de-datos/practicas/soluciones/practica_1_resuelta.py
"""

import sqlite3
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from practica_1 import leer_productos


def crear_y_cargar_productos(conexion: sqlite3.Connection, productos: list[dict[str, str]]) -> int:
    sql = (
        "INSERT INTO productos (producto_id, producto, categoria, precio, coste) "
        "VALUES (:producto_id, :producto, :categoria, :precio, :coste)"
    )
    with conexion:
        conexion.execute("DROP TABLE IF EXISTS productos")
        conexion.execute(
            "CREATE TABLE productos ("
            "producto_id INTEGER PRIMARY KEY, "
            "producto TEXT, "
            "categoria TEXT, "
            "precio REAL, "
            "coste REAL)"
        )
        cursor = conexion.executemany(sql, productos)
        return cursor.rowcount


def precio_medio_por_categoria(conexion: sqlite3.Connection) -> dict[str, float]:
    consulta = "SELECT categoria, ROUND(AVG(precio), 2) FROM productos GROUP BY categoria ORDER BY categoria"
    return {categoria: media for categoria, media in conexion.execute(consulta).fetchall()}


def productos_con_mayor_margen(conexion: sqlite3.Connection, limite: int) -> list[dict[str, float | str]]:
    conexion.row_factory = sqlite3.Row
    consulta = "SELECT producto, ROUND(precio - coste, 2) AS margen FROM productos ORDER BY margen DESC LIMIT ?"
    return [
        {"producto": fila["producto"], "margen": fila["margen"]}
        for fila in conexion.execute(consulta, (limite,)).fetchall()
    ]


def contar_por_categoria_y_tope(conexion: sqlite3.Connection, categoria: str, precio_maximo: float) -> int:
    consulta = "SELECT COUNT(*) FROM productos WHERE categoria = ? AND precio <= ?"
    return int(conexion.execute(consulta, (categoria, precio_maximo)).fetchone()[0])


if __name__ == "__main__":
    productos = leer_productos()
    assert len(productos) == 36

    conexion = sqlite3.connect(":memory:", autocommit=False)
    try:
        insertados = crear_y_cargar_productos(conexion, productos)
        assert insertados == 36

        medias = precio_medio_por_categoria(conexion)
        assert len(medias) == 6
        assert medias["Electrónica"] == 164.97
        assert medias["Accesorios"] == 25.1

        top = productos_con_mayor_margen(conexion, 3)
        assert len(top) == 3
        assert top[0] == {"producto": "Tienda Cabrales 4P", "margen": 112.71}
        assert top[1] == {"producto": "Chaqueta de plumas Vallibierna", "margen": 109.5}
        assert top[2] == {"producto": "Chaqueta Posets", "margen": 93.08}

        assert contar_por_categoria_y_tope(conexion, "Calzado", 120.0) == 4
        assert contar_por_categoria_y_tope(conexion, "x' OR '1'='1", 999.0) == 0
    finally:
        conexion.close()

    print("Práctica superada: el catálogo de Brújula en SQLite cuadra")
