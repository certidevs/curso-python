"""Práctica 2: transacciones, búsqueda segura y cruce con documentos.

Junta varias piezas del módulo sobre una base SQLite en memoria cargada con
`datos/clientes.csv`, `datos/pedidos.csv` y `datos/productos.csv`:

1. Buscar clientes por ciudad usando marcadores `?` (sin inyección SQL).
2. Guardar una cabecera y sus líneas en una sola transacción: si alguna línea
   incumple `CHECK (unidades > 0)` o repite un `pedido_id`, se deshace todo.
3. Resumir pedidos cancelados por canal en un `DataFrame` con `pd.read_sql()`.
4. Convertir una lista de documentos de reseñas (estilo MongoDB) en `DataFrame`
   con `_id` como texto y cruzarla con los productos por `producto_id`.

Ejecuta:

    uv run python 11-bases-de-datos/practicas/practica_2.py

La solución está en soluciones/practica_2_resuelta.py.
"""

import sqlite3
from pathlib import Path

import pandas as pd

DATOS = Path(__file__).resolve().parents[2] / "datos"


def preparar_base() -> sqlite3.Connection:
    """Crea la base SQLite en memoria con clientes, pedidos, productos y líneas. Ya está hecho."""
    conexion = sqlite3.connect(":memory:", autocommit=False)
    for tabla in ("clientes", "pedidos", "productos"):
        pd.read_csv(DATOS / f"{tabla}.csv").to_sql(tabla, conexion, index=False)
    conexion.execute(
        "CREATE TABLE lineas_nuevas (pedido_id INTEGER, producto_id INTEGER, unidades INTEGER CHECK (unidades > 0))"
    )
    conexion.commit()
    return conexion


def buscar_clientes_por_ciudad(conexion: sqlite3.Connection, ciudad: str) -> list[tuple[int, str]]:
    """Devuelve `(cliente_id, nombre)` de la ciudad indicada, ordenados por `cliente_id`.

    Usa un marcador `?` para evitar inyección SQL.
    """
    raise NotImplementedError


def registrar_pedido_con_lineas(
    conexion: sqlite3.Connection,
    pedido: tuple[int, int, str, str, str],
    lineas: list[tuple[int, int, int]],
) -> bool:
    """Inserta `pedido` en `pedidos` y `lineas` en `lineas_nuevas` como transacción.

    Devuelve `True` si se confirma todo. Si falla por `sqlite3.IntegrityError`,
    llama a `rollback()` y devuelve `False` sin dejar la cabecera guardada.
    """
    raise NotImplementedError


def cancelados_por_canal(conexion: sqlite3.Connection, estado: str) -> pd.DataFrame:
    """Devuelve un DataFrame con columnas `canal` y `pedidos` ordenado por `canal`.

    Usa `pd.read_sql()` con `params=(estado,)`.
    """
    raise NotImplementedError


def cruzar_documentos_con_productos(conexion: sqlite3.Connection, documentos: list[dict]) -> pd.DataFrame:
    """Convierte `documentos` en DataFrame (`_id` como texto) y lo cruza con `productos`.

    Cada documento trae `_id`, `producto_id` y `nota`. Conserva todos los
    documentos (left join) e incluye la columna `producto` de la tabla SQL.
    """
    raise NotImplementedError


if __name__ == "__main__":
    conexion = preparar_base()
    try:
        zaragoza = buscar_clientes_por_ciudad(conexion, "Zaragoza")
        assert len(zaragoza) == 88, f"Esperaba 88 clientes en Zaragoza y hay {len(zaragoza)}"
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
        assert ok is True, "El pedido válido debe confirmarse"
        assert mal is False, "El pedido con 0 unidades debe descartarse"
        assert conexion.execute("SELECT COUNT(*) FROM pedidos WHERE pedido_id IN (90001, 90002)").fetchone()[0] == 1, (
            "No debe quedar la cabecera del pedido descartado"
        )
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
        assert pd.api.types.is_string_dtype(cruce["_id"]), "`_id` debe quedar como texto"
        assert "producto" in cruce.columns
        assert len(cruce) == 2
        assert cruce["producto"].notna().all()
    finally:
        conexion.close()

    print("Práctica superada: transacciones, parámetros y cruce SQL/documentos correctos")
