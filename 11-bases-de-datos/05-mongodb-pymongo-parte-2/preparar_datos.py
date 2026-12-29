import csv
from datetime import datetime
from pathlib import Path

from bson.decimal128 import Decimal128
from pymongo import MongoClient

DATOS = Path("datos") if Path("datos").is_dir() else Path(__file__).resolve().parents[2] / "datos"

client = MongoClient("mongodb://localhost:27017/")
client.drop_database("biblioteca")
client.drop_database("tienda")

campos = ["titulo", "autor", "tema", "precio", "año_publicacion", "descripcion"]
libros = [
    ("Aprende Python en 24 horas", "Lucía Ortega", "Python", 24.5, 2022,
     "Python avanzado y programación práctica."),
    ("JavaScript al día", "Noa Martín", "JavaScript", 28, 2021,
     "Introducción a JavaScript."),
    ("Python práctico", "Ariadna Soler", "Python", 42, 2023,
     "Ejercicios de Python para empezar."),
    ("Astronomía para empezar", "Leo Campos", "Ciencia", 18, 2019,
     "Una guía básica del cielo nocturno."),
]
client.biblioteca.libros.insert_many([dict(zip(campos, x)) for x in libros])

with (DATOS / "productos.csv").open(encoding="utf-8", newline="") as fichero:
    ids = {f["producto"]: f["producto_id"] for f in csv.DictReader(fichero)}

with (DATOS / "ventas.csv").open(encoding="utf-8", newline="") as fichero:
    ventas = [
        {
            "estado": "completado",
            "categoria": f["categoria"],
            "importe": Decimal128(f["importe"]),
            "fecha": datetime.fromisoformat(f["fecha"]),
            "producto_id": ids[f["producto"]],
            "producto_nombre": f["producto"],
            "cantidad": int(f["unidades"]),
        }
        for f in csv.DictReader(fichero)
    ]
client.tienda.ventas.insert_many(ventas)
client.close()
print("Datos cargados")
