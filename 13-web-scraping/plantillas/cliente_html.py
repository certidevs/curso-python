"""Cliente HTML reutilizable con robots.txt, User-Agent y reintentos.

No pertenece a ninguna lección concreta: es una pieza lista para copiar a un
proyecto propio que recorra páginas HTML respetando los límites del servidor.

Ejecuta sus autocomprobaciones sin internet con:

    uv run python 13-web-scraping/plantillas/cliente_html.py
"""

import time
from collections.abc import Iterator
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from threading import Thread
from urllib.parse import urljoin, urlsplit
from urllib.robotparser import RobotFileParser

import requests
from bs4 import BeautifulSoup


class ClienteHTML:
    """Descarga páginas HTML con sesión, `robots.txt` y reintentos ante fallos temporales."""

    def __init__(self, agente: str, pausa: float = 0.0, reintentos: int = 2, timeout: float = 10.0) -> None:
        self.agente = agente
        self.pausa = pausa
        self.reintentos = reintentos
        self.timeout = timeout
        self.sesion = requests.Session()
        self.sesion.headers["User-Agent"] = agente
        self._reglas: dict[str, RobotFileParser] = {}

    def _permitido(self, url: str) -> bool:
        partes = urlsplit(url)
        raiz = f"{partes.scheme}://{partes.netloc}"
        if raiz not in self._reglas:
            reglas = RobotFileParser(f"{raiz}/robots.txt")
            reglas.read()
            self._reglas[raiz] = reglas
        return self._reglas[raiz].can_fetch(self.agente, url)

    def obtener_sopa(self, url: str) -> BeautifulSoup:
        """Comprueba `robots.txt`, descarga `url` con reintentos y devuelve un `BeautifulSoup`."""
        if not self._permitido(url):
            raise PermissionError(f"robots.txt no permite acceder a {url}")

        ultimo_error: Exception | None = None
        for intento in range(self.reintentos + 1):
            try:
                respuesta = self.sesion.get(url, timeout=self.timeout)
                if respuesta.status_code >= 500 and intento < self.reintentos:
                    time.sleep(self.pausa)
                    continue
                respuesta.raise_for_status()
                return BeautifulSoup(respuesta.content, "html.parser")
            except requests.RequestException as error:
                ultimo_error = error
                if intento == self.reintentos:
                    raise
                time.sleep(self.pausa)
        raise RuntimeError(f"No se pudo descargar {url}") from ultimo_error

    def recorrer_paginas(self, url_inicial: str, selector_siguiente: str = "a[rel='next']") -> Iterator[BeautifulSoup]:
        """Entrega el `BeautifulSoup` de cada página mientras exista un enlace siguiente."""
        url: str | None = url_inicial
        while url:
            soup = self.obtener_sopa(url)
            yield soup
            enlace = soup.select_one(selector_siguiente)
            url = urljoin(url, enlace["href"]) if enlace and enlace.get("href") else None
            if url and self.pausa > 0:
                time.sleep(self.pausa)

    def cerrar(self) -> None:
        self.sesion.close()

    def __enter__(self) -> "ClienteHTML":
        return self

    def __exit__(self, *_: object) -> None:
        self.cerrar()


if __name__ == "__main__":
    intentos_fallo = {"n": 0}

    class _ServidorPrueba(BaseHTTPRequestHandler):
        def do_GET(self) -> None:
            if self.path == "/robots.txt":
                cuerpo, codigo = "User-agent: *\nDisallow: /bloqueado/\n", 200
            elif self.path == "/p1.html":
                cuerpo, codigo = '<p>Uno</p><a rel="next" href="/p2.html">Sig</a>', 200
            elif self.path == "/p2.html" and intentos_fallo["n"] == 0:
                intentos_fallo["n"] += 1
                cuerpo, codigo = "fallo temporal", 503
            elif self.path == "/p2.html":
                cuerpo, codigo = "<p>Dos</p>", 200
            else:
                cuerpo, codigo = "no encontrado", 404
            datos = cuerpo.encode("utf-8")
            self.send_response(codigo)
            self.send_header("Content-Type", "text/html; charset=utf-8")
            self.send_header("Content-Length", str(len(datos)))
            self.end_headers()
            self.wfile.write(datos)

        def log_message(self, format: str, *args: object) -> None:
            pass

    srv = ThreadingHTTPServer(("127.0.0.1", 0), _ServidorPrueba)
    Thread(target=srv.serve_forever, daemon=True).start()
    base = f"http://127.0.0.1:{srv.server_address[1]}"
    try:
        with ClienteHTML("brujula-cliente/1.0", pausa=0.0, reintentos=2) as cliente:
            textos = [s.p.get_text() for s in cliente.recorrer_paginas(f"{base}/p1.html")]
            assert textos == ["Uno", "Dos"], f"Reintento o paginación incorrectos: {textos}"
            assert intentos_fallo["n"] == 1
            try:
                cliente.obtener_sopa(f"{base}/bloqueado/secreto.html")
                raise AssertionError("Debía rechazar la ruta prohibida por robots.txt")
            except PermissionError:
                pass
    finally:
        srv.shutdown()
        srv.server_close()

    print("Autocomprobaciones de ClienteHTML superadas")
