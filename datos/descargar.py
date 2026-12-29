"""Descarga los datos de Brújula y los deja en esta carpeta.

Uso, desde la carpeta del repositorio:

    uv run python datos/descargar.py

Baja dos paquetes: el de la tienda, con ventas, pedidos y clientes, y el del
buzón de mensajes, que usan las lecciones de paquetes, de tipos y de APIs. Si ya
están descargados, no vuelve a bajar nada.
"""

import shutil
import sys
import urllib.request
import zipfile
from pathlib import Path

BASE = "https://files.certidevs.com/downloads"
AQUI = Path(__file__).resolve().parent

# Paquete, dirección y ficheros que se sacan de él
PAQUETES = [
    (
        "brujula.zip",
        f"{BASE}/a839300e4624dff4/brujula.zip",
        [
            "brujula/LEEME.txt",
            "brujula/datos/ventas_semana.csv",
            "brujula/datos/ventas.csv",
            "brujula/datos/pedidos.csv",
            "brujula/datos/lineas_pedido.csv",
            "brujula/datos/productos.csv",
            "brujula/datos/clientes.csv",
            "brujula/datos/opiniones.csv",
            "brujula/datos/exportacion_pedidos.csv",
        ],
    ),
    (
        "asistente.zip",
        f"{BASE}/1866af1a10f4225e/asistente.zip",
        [
            "asistente/datos/mensajes.csv",
            "asistente/datos/formulario.jsonl",
            "asistente/datos/pedidos.csv",
            "asistente/datos/registro_2025.jsonl",
        ],
    ),
]
# Los dos paquetes traen un pedidos.csv distinto: el del buzón se guarda con otro nombre
RENOMBRAR = {"asistente/datos/pedidos.csv": "pedidos_2025.csv"}


def descargar(nombre: str, direccion: str) -> Path:
    """Baja el paquete si todavía no está."""
    destino = AQUI / nombre
    if destino.exists():
        print(f"Ya está descargado: {nombre}")
        return destino
    print(f"Descargando {nombre}...")
    parcial = destino.with_suffix(".parcial")
    with urllib.request.urlopen(direccion) as respuesta, parcial.open("wb") as fichero:
        shutil.copyfileobj(respuesta, fichero)
    parcial.replace(destino)
    return destino


def sacar(paquete: Path, ficheros: list[str]) -> None:
    """Copia los ficheros del paquete en la carpeta datos."""
    with zipfile.ZipFile(paquete) as archivo:
        faltan = sorted(set(ficheros) - set(archivo.namelist()))
        if faltan:
            sys.exit(f"{paquete.name} no trae {', '.join(faltan)}. Borra ese fichero y vuelve a descargarlo.")
        for nombre in ficheros:
            destino = AQUI / RENOMBRAR.get(nombre, Path(nombre).name)
            with archivo.open(nombre) as origen, destino.open("wb") as fichero:
                shutil.copyfileobj(origen, fichero)
            print(f"  datos/{destino.name}")


if __name__ == "__main__":
    for nombre, direccion, ficheros in PAQUETES:
        sacar(descargar(nombre, direccion), ficheros)
    print("Listo: ya puedes ejecutar las lecciones.")
