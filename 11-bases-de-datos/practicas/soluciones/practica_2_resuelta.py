"""Solución de la práctica 2: transacciones, búsqueda segura y cruce con documentos.

uv run python 11-bases-de-datos/practicas/soluciones/practica_2_resuelta.py
"""

import sqlite3
import sys
from pathlib import Path

import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from practica_2 import preparar_base


def buscar_clientes_por_ciudad(conexion: sqlite3.Connection, ciudad: str) -> list[tuple[int, str]]:
    consulta = "SELECT cliente_id, nombre FROM clientes WHERE ciudad = ? ORDER BY cliente_id"
    return conexion.execute(consulta, (ciudad,)).fetchall()


def registrar_pedido_con_lineas(
    conexion: sqlite3.Connection,
    pedido: tuple[int, int, str, str, str],
    lineas: list[tuple[int, int, int]],
) -> bool:
    try:
        conexion.execute(
            "INSERT INTO pedidos (pedido_id, cliente_id, fecha, canal, estado) VALUES (?, ?, ?, ?, ?)",
            pedido,
        )
        conexion.executemany(
            "INSERT INTO lineas_nuevas (pedido_id, producto_id, unidades) VALUES (?, ?, ?)",
            lineas,
        )
        conexion.commit()
        return True
    except sqlite3.IntegrityError:
        conexion.rollback()
        return False


def cancelados_por_canal(conexion: sqlite3.Connection, estado: str) -> pd.DataFrame:
    consulta = "SELECT canal, COUNT(*) AS pedidos FROM pedidos WHERE estado = ? GROUP BY canal ORDER BY canal"
    return pd.read_sql(consulta, conexion, params=(estado,))


def cruzar_documentos_con_productos(conexion: sqlite3.Connection, documentos: list[dict]) -> pd.DataFrame:
    df_docs = pd.DataFrame(documentos)
    df_docs["_id"] = df_docs["_id"].astype(str)
    df_productos = pd.read_sql("SELECT producto_id, producto FROM productos", conexion)
    return df_docs.merge(df_productos, on="producto_id", how="left")


if __name__ == "__main__":
    conexion = preparar_base()
    try:
        zaragoza = buscar_clientes_por_ciudad(conexion, "Zaragoza")
        assert len(zaragoza) == 88
        assert buscar_clientes_por_ciudad(conexion, "x' OR '1'='1") == []

        ok = registrar_pedido_con_lineas(
            conexion,
            (90001, 24, "2026-01-10", "Web", "Entregado"),
            [(90001, 101, 2), (90001, 102, 1)],
        )
        mal = registrar_pedido_con_lineas(
            conexion,
            (90002, 25, "2026-01-10", "App", "Entregado"),
            [(90002, 101, 1), (90002, 103, 0)],
        )
        assert ok is True
        assert mal is False
        assert conexion.execute("SELECT COUNT(*) FROM pedidos WHERE pedido_id IN (90001, 90002)").fetchone()[0] == 1
        assert conexion.execute("SELECT COUNT(*) FROM lineas_nuevas").fetchone()[0] == 2

        resumen = cancelados_por_canal(conexion, "Cancelado")
        assert list(resumen.columns) == ["canal", "pedidos"]
        assert dict(zip(resumen["canal"], resumen["pedidos"])) == {
            "App": 59,
            "Tienda": 36,
            "Web": 135,
        }

        docs = [
            {"_id": 1, "producto_id": 101, "nota": 5},
            {"_id": 2, "producto_id": 102, "nota": 4},
        ]
        cruce = cruzar_documentos_con_productos(conexion, docs)
        assert pd.api.types.is_string_dtype(cruce["_id"])
        assert "producto" in cruce.columns
        assert len(cruce) == 2
        assert cruce["producto"].notna().all()
    finally:
        conexion.close()

    print("Práctica superada: transacciones, parámetros y cruce SQL/documentos correctos")
