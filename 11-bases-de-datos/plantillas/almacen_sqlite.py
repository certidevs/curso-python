"""Almacén SQLite reutilizable con consultas parametrizadas y transacciones.

No pertenece a ninguna lección concreta: es una pieza lista para copiar a un
proyecto propio que necesite leer y escribir filas en SQLite con seguridad.

Ejecuta sus autocomprobaciones con:

    uv run python 11-bases-de-datos/plantillas/almacen_sqlite.py
"""

import sqlite3
from collections.abc import Iterable, Iterator, Mapping, Sequence
from contextlib import contextmanager
from pathlib import Path
from typing import Any


class AlmacenSQLite:
    """Envoltorio pequeño sobre `sqlite3` con `row_factory` y transacciones."""

    def __init__(self, ruta: str | Path = ":memory:") -> None:
        self.ruta = str(ruta)
        self.conexion = sqlite3.connect(self.ruta, autocommit=False)
        self.conexion.row_factory = sqlite3.Row
        self.conexion.execute("PRAGMA foreign_keys = ON")

    def ejecutar_esquema(self, sentencias: Sequence[str]) -> None:
        """Ejecuta una lista de órdenes DDL dentro de una transacción."""
        with self.transaccion():
            for sql in sentencias:
                self.conexion.execute(sql)

    @contextmanager
    def transaccion(self) -> Iterator[sqlite3.Connection]:
        """Confirma al salir sin errores y deshace si ocurre una excepción."""
        try:
            yield self.conexion
            self.conexion.commit()
        except Exception:
            self.conexion.rollback()
            raise

    def consultar(self, sql: str, params: Sequence[Any] | Mapping[str, Any] = ()) -> list[dict[str, Any]]:
        """Devuelve todas las filas de un SELECT como lista de diccionarios."""
        cursor = self.conexion.execute(sql, params)
        return [dict(fila) for fila in cursor.fetchall()]

    def insertar_muchos(self, sql: str, filas: Iterable[Sequence[Any] | Mapping[str, Any]]) -> int:
        """Inserta varias filas en una transacción y devuelve cuántas entraron."""
        with self.transaccion():
            cursor = self.conexion.executemany(sql, filas)
            return cursor.rowcount

    def cerrar(self) -> None:
        self.conexion.close()

    def __enter__(self) -> "AlmacenSQLite":
        return self

    def __exit__(self, *_: object) -> None:
        self.cerrar()


if __name__ == "__main__":
    with AlmacenSQLite(":memory:") as almacen:
        almacen.ejecutar_esquema(
            [
                "CREATE TABLE articulos ("
                "id INTEGER PRIMARY KEY, "
                "nombre TEXT NOT NULL, "
                "stock INTEGER CHECK (stock >= 0))",
            ]
        )
        n = almacen.insertar_muchos(
            "INSERT INTO articulos (id, nombre, stock) VALUES (:id, :nombre, :stock)",
            [
                {"id": 1, "nombre": "Brújula Silva", "stock": 5},
                {"id": 2, "nombre": "Cantimplora", "stock": 8},
            ],
        )
        assert n == 2

        filas = almacen.consultar("SELECT nombre, stock FROM articulos WHERE stock >= ?", (6,))
        assert filas == [{"nombre": "Cantimplora", "stock": 8}]

        # La inyección SQL no devuelve nada porque el valor viaja como parámetro
        assert almacen.consultar("SELECT * FROM articulos WHERE nombre = ?", ("x' OR '1'='1",)) == []

        # Una transacción con error deshace también la primera inserción
        try:
            with almacen.transaccion() as con:
                con.execute("INSERT INTO articulos VALUES (3, 'Mochila', 4)")
                con.execute("INSERT INTO articulos VALUES (4, 'Inválido', -1)")
        except sqlite3.IntegrityError:
            pass

        assert len(almacen.consultar("SELECT id FROM articulos")) == 2

    print("Autocomprobaciones de AlmacenSQLite superadas")
