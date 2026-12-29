"""Práctica 2: recorrer un catálogo paginado y cruzarlo con pandas.

Al ejecutar el script se arranca un servidor HTTP local temporal con
`robots.txt` y dos páginas de reseñas enlazadas con `rel="next"`. Tu tarea:

1. Comprobar en `robots.txt` si tu `User-Agent` puede visitar una ruta.
2. Recorrer todas las páginas usando una `requests.Session` con `User-Agent`,
   `timeout=5`, `raise_for_status()` y `urljoin()`.
3. Construir un `DataFrame` con las reseñas y cruzarlo (`left join`) con
   `datos/productos.csv` para añadir la nota media y el número de reseñas.

Ejecuta:

    uv run python 13-web-scraping/practicas/practica_2.py

La solución está en soluciones/practica_2_resuelta.py.
"""

from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from threading import Thread
from urllib.parse import urljoin
from urllib.robotparser import RobotFileParser

import pandas as pd
import requests
from bs4 import BeautifulSoup

DATOS = Path(__file__).resolve().parents[2] / "datos"

PAGINAS = {
    "/robots.txt": "User-agent: *\nDisallow: /privado/\n",
    "/resenas_1.html": """<!doctype html><meta charset="utf-8">
        <div class="resena" data-producto="101"><span class="nota">5</span></div>
        <div class="resena" data-producto="102"><span class="nota">4</span></div>
        <a rel="next" href="/resenas_2.html">Siguiente</a>""",
    "/resenas_2.html": """<!doctype html><meta charset="utf-8">
        <div class="resena" data-producto="101"><span class="nota">3</span></div>
        <div class="resena" data-producto="103"><span class="nota">5</span></div>""",
}


class _Manejador(BaseHTTPRequestHandler):
    def do_GET(self) -> None:
        cuerpo = PAGINAS.get(self.path)
        if cuerpo is None:
            self.send_response(404)
            self.end_headers()
            return
        datos = cuerpo.encode("utf-8")
        tipo = "text/plain; charset=utf-8" if self.path.endswith(".txt") else "text/html; charset=utf-8"
        self.send_response(200)
        self.send_header("Content-Type", tipo)
        self.send_header("Content-Length", str(len(datos)))
        self.end_headers()
        self.wfile.write(datos)

    def log_message(self, format: str, *args: object) -> None:
        pass


def arrancar_servidor() -> tuple[ThreadingHTTPServer, str]:
    servidor = ThreadingHTTPServer(("127.0.0.1", 0), _Manejador)
    hilo = Thread(target=servidor.serve_forever, daemon=True)
    hilo.start()
    puerto = servidor.server_address[1]
    return servidor, f"http://127.0.0.1:{puerto}"


def esta_permitido(url_robots: str, agente: str, url: str) -> bool:
    """Devuelve `True` si `robots.txt` permite que `agente` consulte `url`."""
    raise NotImplementedError


def descargar_resenas(url_inicial: str, agente: str) -> list[dict]:
    """Recorre todas las páginas siguiendo `a[rel='next']` y devuelve las reseñas.

    Cada diccionario tiene `producto_id` (int) y `nota` (float).
    """
    raise NotImplementedError


def enriquecer_catalogo(productos: pd.DataFrame, resenas: list[dict]) -> pd.DataFrame:
    """Cruza `productos` con la media (`media`) y el recuento (`total`) de `resenas`.

    Usa `how="left"` sobre `producto_id` para conservar los 36 productos.
    """
    raise NotImplementedError


if __name__ == "__main__":
    servidor, base = arrancar_servidor()
    try:
        agente = "brujula-practica/1.0"
        url_robots = f"{base}/robots.txt"
        assert esta_permitido(url_robots, agente, f"{base}/resenas_1.html") is True
        assert esta_permitido(url_robots, agente, f"{base}/privado/datos.html") is False

        resenas = descargar_resenas(f"{base}/resenas_1.html", agente)
        assert len(resenas) == 4, f"Esperaba 4 reseñas en dos páginas y llegaron {len(resenas)}"
        assert resenas[0] == {"producto_id": 101, "nota": 5.0}
        assert resenas[2] == {"producto_id": 101, "nota": 3.0}

        productos = pd.read_csv(DATOS / "productos.csv")
        enriquecido = enriquecer_catalogo(productos, resenas)
        assert len(enriquecido) == 36, "Deben conservarse los 36 productos"
        fila_101 = enriquecido[enriquecido["producto_id"] == 101].iloc[0]
        assert fila_101["media"] == 4.0, f"La media del producto 101 es 4.0, no {fila_101['media']}"
        assert fila_101["total"] == 2
        fila_104 = enriquecido[enriquecido["producto_id"] == 104].iloc[0]
        assert pd.isna(fila_104["media"]), "Los productos sin reseñas deben quedar con NaN"
    finally:
        servidor.shutdown()
        servidor.server_close()

    print("Práctica superada: robots.txt, paginación HTTP y cruce con pandas correctos")
