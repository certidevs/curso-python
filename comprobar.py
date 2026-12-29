"""Ejecuta el código del repositorio y avisa de lo que falla.

Uso, desde la carpeta del repositorio:

    uv run python comprobar.py                # todo lo que funciona sin servidores
    uv run python comprobar.py 02 05          # solo esos módulos
    uv run python comprobar.py --servidores   # también las lecciones de MySQL y MongoDB

Las prácticas sin resolver y los ejemplos que visitan webs de internet solo se
compilan: los primeros fallan a propósito y los segundos dependen de páginas
que no son nuestras.
"""

import argparse
import csv
import json
import os
import shutil
import subprocess
import sys
import time
import urllib.request
from pathlib import Path

RAIZ = Path(__file__).resolve().parent
VENTAS = "datos/ventas_semana.csv"
ESPERA = 300

SYS = "04-biblioteca-estandar/13-modulo-sys"
FLUJOS = "05-entrada-y-salida/03-stdin-stdout-stderr"
IMPORTAR = "06-modulos-y-paquetes/01-import-modulos-paquetes"
CREAR = "06-modulos-y-paquetes/02-crear-modulos-paquetes"
DOTENV = "07-entornos-y-dependencias/06-dotenv"
WEB = "13-web-scraping"

# Programas que reciben argumentos
ARGUMENTOS = {
    f"{SYS}/ver_datos.py": [VENTAS, "Web"],
    f"{SYS}/suma.py": [VENTAS],
    f"{SYS}/resumen.py": [VENTAS],
    "04-biblioteca-estandar/14-os/resumen.py": [VENTAS],
    "06-modulos-y-paquetes/03-argparse/ventas.py": ["resumen", "--mes", "2025-06"],
}
# Paquetes que se ejecutan con python -m: carpeta que los contiene, módulo y paquete
PAQUETES = [(IMPORTAR, "tienda.aplicacion", "tienda"), (CREAR, "buzon", "buzon")]
# Visitan páginas de internet o tienen avisos puestos a propósito
SOLO_COMPILAR = (
    "07-entornos-y-dependencias/07-ruff/demo/",
    f"{WEB}/05-beautiful-soup-autenticacion-acceso-a-recursos-protegidos/",
    f"{WEB}/06-beautiful-soup-combinacion-selenium/",
    f"{WEB}/07-web-scraping-para-ciencia-de-datos/",
)
# Necesitan MySQL en el puerto 13307 o MongoDB en el 27017
CON_SERVIDOR = (
    "11-bases-de-datos/03-mysql-connector/",
    "11-bases-de-datos/04-mongodb-pymongo-parte-1/",
    "11-bases-de-datos/05-mongodb-pymongo-parte-2/",
)
# Leen una web de prueba que se sirve en este ordenador
CON_WEB_LOCAL = (
    f"{WEB}/01-beautiful-soup-introduccion-e-instalacion",
    f"{WEB}/04-beautiful-soup-web-scraping-de-html",
)
PRIMERO = ("cargar_catalogo.py", "preparar_datos.py", "crear_web.py")
# Lo que los ejemplos dejan en la raíz: se quita al empezar, porque alguno no escribe dos veces
RESTOS = ("brujula", "entrada", "informe.txt", "raro.zip", "raro.tar.gz", "ventas.csv.gz", "confidencial.zip")


def entrada(ruta: str) -> str:
    """Lo que se escribe por teclado o llega por una tubería."""
    if ruta.endswith("/edad.py"):
        return "25\n"
    if ruta == f"{FLUJOS}/media.py":
        with (RAIZ / VENTAS).open(encoding="utf-8", newline="") as fichero:
            return "".join(f"{fila[9]}\n" for fila in csv.reader(fichero))
    if ruta == f"{FLUJOS}/procesar.py":
        return (RAIZ / FLUJOS / "datos.json").read_text(encoding="utf-8")
    return ""


def ejecutar(orden: list[str], teclado: str = "", **entorno: str) -> str:
    """Ejecuta una orden y devuelve el error, o un texto vacío si va bien."""
    try:
        hecho = subprocess.run(
            [sys.executable, *orden],
            cwd=RAIZ,
            input=teclado,
            capture_output=True,
            text=True,
            encoding="utf-8",
            env={**os.environ, "PYTHONIOENCODING": "utf-8", **entorno},
            timeout=ESPERA,
        )
    except subprocess.TimeoutExpired:
        return f"No ha terminado en {ESPERA} segundos"
    return "" if hecho.returncode == 0 else (hecho.stderr or hecho.stdout)[-2500:]


def compilar(fichero: Path) -> str:
    """Comprueba la sintaxis sin ejecutar nada."""
    texto = fichero.read_text(encoding="utf-8")
    if fichero.suffix == ".ipynb":
        celdas = json.loads(texto)["cells"]
        codigos = ["".join(celda["source"]) for celda in celdas if celda["cell_type"] == "code"]
    else:
        codigos = [texto]
    try:
        for codigo in codigos:
            if not codigo.lstrip().startswith(("%", "!")):
                compile(codigo, str(fichero), "exec")
    except SyntaxError as error:
        return f"SyntaxError: {error}"
    return ""


def cuaderno(ruta: str) -> str:
    """Ejecuta un cuaderno entero sin guardar los resultados."""
    return ejecutar(["-m", "jupyter", "nbconvert", "--to", "notebook", "--execute", "--stdout", ruta])


def con_web(ruta: str, carpeta: str) -> str:
    """Sirve la web de prueba de la lección mientras se ejecuta su cuaderno."""
    orden = [sys.executable, "-m", "http.server", "8731", "--bind", "127.0.0.1", "--directory", f"{carpeta}/web"]
    servidor = subprocess.Popen(orden, cwd=RAIZ, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    try:
        for _ in range(50):
            try:
                urllib.request.urlopen("http://127.0.0.1:8731/", timeout=1).close()
                break
            except OSError:
                time.sleep(0.2)
        return cuaderno(ruta)
    finally:
        servidor.terminate()
        servidor.wait()


def comprobar(fichero: Path, servidores: bool) -> tuple[str, str]:
    """Devuelve qué se ha hecho con un fichero y el error, si lo hay."""
    ruta = fichero.relative_to(RAIZ).as_posix()
    if "/practicas/practica_" in ruta or ruta.startswith(SOLO_COMPILAR):
        return "compila", compilar(fichero)
    if ruta.startswith(CON_SERVIDOR) and not servidores:
        return "compila", compilar(fichero)
    for carpeta, _, paquete in PAQUETES:
        if ruta.startswith(f"{carpeta}/{paquete}/"):
            return "compila", compilar(fichero)
    if fichero.suffix == ".ipynb":
        for carpeta in CON_WEB_LOCAL:
            if ruta.startswith(f"{carpeta}/"):
                return "ejecuta", con_web(ruta, carpeta)
        return "ejecuta", cuaderno(ruta)
    if ruta == f"{DOTENV}/validar.py":
        orden = ["-m", "dotenv", "-f", f"{DOTENV}/.env.example", "run", "--", sys.executable, ruta]
        return "ejecuta", ejecutar(orden)
    return "ejecuta", ejecutar([ruta, *ARGUMENTOS.get(ruta, [])], entrada(ruta))


def main() -> int:
    analizador = argparse.ArgumentParser(description="Ejecuta el código del repositorio y avisa de lo que falla.")
    analizador.add_argument("modulos", nargs="*", help="números de módulo, por ejemplo 02 05")
    analizador.add_argument("--servidores", action="store_true", help="ejecuta también MySQL y MongoDB")
    opciones = analizador.parse_args()

    if not (RAIZ / VENTAS).exists():
        print("Faltan los datos: ejecuta antes uv run python datos/descargar.py")
        return 2

    for resto in RESTOS:
        if (RAIZ / resto).is_dir():
            shutil.rmtree(RAIZ / resto)
        else:
            (RAIZ / resto).unlink(missing_ok=True)

    elegidos = [numero.zfill(2) for numero in opciones.modulos]
    carpetas = [c for c in sorted(RAIZ.glob("[0-9][0-9]-*")) if not elegidos or c.name[:2] in elegidos]
    ficheros = [
        f
        for c in carpetas
        for f in c.rglob("*")
        if f.suffix in {".py", ".ipynb"} and ".ipynb_checkpoints" not in f.parts
    ]
    ficheros.sort(key=lambda f: (f.parent.as_posix(), f.name not in PRIMERO, f.name))

    fallos = 0
    cuenta = {"ejecuta": 0, "compila": 0}
    for fichero in ficheros:
        accion, error = comprobar(fichero, opciones.servidores)
        cuenta[accion] += 1
        fallos += bool(error)
        print(f"{'FALLA' if error else 'bien '} {accion} {fichero.relative_to(RAIZ).as_posix()}", flush=True)
        if error:
            print(error)
    for carpeta, modulo, _ in PAQUETES:
        if (RAIZ / carpeta).parent in carpetas:
            error = ejecutar(["-m", modulo], PYTHONPATH=str(RAIZ / carpeta))
            cuenta["ejecuta"] += 1
            fallos += bool(error)
            print(f"{'FALLA' if error else 'bien '} ejecuta python -m {modulo}", flush=True)
            if error:
                print(error)

    print(f"\n{cuenta['ejecuta']} ejecutados, {cuenta['compila']} solo compilados, {fallos} con fallos")
    return 1 if fallos else 0


if __name__ == "__main__":
    sys.exit(main())
