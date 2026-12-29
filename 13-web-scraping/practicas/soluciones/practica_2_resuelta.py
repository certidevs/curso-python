"""Solución de la práctica 2: recorrer un catálogo paginado y cruzarlo con pandas.

uv run python 13-web-scraping/practicas/soluciones/practica_2_resuelta.py
"""

import sys
from pathlib import Path
from urllib.parse import urljoin
from urllib.robotparser import RobotFileParser

import pandas as pd
import requests
from bs4 import BeautifulSoup

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from practica_2 import DATOS, arrancar_servidor


def esta_permitido(url_robots: str, agente: str, url: str) -> bool:
    reglas = RobotFileParser(url_robots)
    reglas.read()
    return reglas.can_fetch(agente, url)


def descargar_resenas(url_inicial: str, agente: str) -> list[dict]:
    resenas: list[dict] = []
    sesion = requests.Session()
    sesion.headers["User-Agent"] = agente
    url: str | None = url_inicial
    while url:
        respuesta = sesion.get(url, timeout=5)
        respuesta.raise_for_status()
        soup = BeautifulSoup(respuesta.content, "html.parser")
        for bloque in soup.select("div.resena"):
            resenas.append(
                {
                    "producto_id": int(bloque["data-producto"]),
                    "nota": float(bloque.select_one(".nota").get_text(strip=True)),
                }
            )
        enlace = soup.select_one("a[rel='next']")
        url = urljoin(url, enlace["href"]) if enlace else None
    return resenas


def enriquecer_catalogo(productos: pd.DataFrame, resenas: list[dict]) -> pd.DataFrame:
    df_resenas = pd.DataFrame(resenas)
    resumen = df_resenas.groupby("producto_id")["nota"].agg(media="mean", total="count").reset_index()
    return productos.merge(resumen, on="producto_id", how="left")


if __name__ == "__main__":
    servidor, base = arrancar_servidor()
    try:
        agente = "brujula-practica/1.0"
        url_robots = f"{base}/robots.txt"
        assert esta_permitido(url_robots, agente, f"{base}/resenas_1.html") is True
        assert esta_permitido(url_robots, agente, f"{base}/privado/datos.html") is False

        resenas = descargar_resenas(f"{base}/resenas_1.html", agente)
        assert len(resenas) == 4
        assert resenas[0] == {"producto_id": 101, "nota": 5.0}
        assert resenas[2] == {"producto_id": 101, "nota": 3.0}

        productos = pd.read_csv(DATOS / "productos.csv")
        enriquecido = enriquecer_catalogo(productos, resenas)
        assert len(enriquecido) == 36
        fila_101 = enriquecido[enriquecido["producto_id"] == 101].iloc[0]
        assert fila_101["media"] == 4.0
        assert fila_101["total"] == 2
        fila_104 = enriquecido[enriquecido["producto_id"] == 104].iloc[0]
        assert pd.isna(fila_104["media"])
    finally:
        servidor.shutdown()
        servidor.server_close()

    print("Práctica superada: robots.txt, paginación HTTP y cruce con pandas correctos")
