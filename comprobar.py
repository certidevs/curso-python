"""Ejecuta el código del repositorio y avisa de lo que falla.

Uso, desde la carpeta del repositorio:

    uv run python comprobar.py                # todo lo que funciona sin servidores
    uv run python comprobar.py 02 05          # solo esos módulos
    uv run python comprobar.py --servidores   # también las lecciones de MySQL y MongoDB

Las prácticas sin resolver y los ejemplos que visitan internet solo se compilan:
las primeras fallan a propósito y los segundos dependen de páginas que no son
nuestras. Los ejemplos que enseñan un error se ejecutan y tienen que terminar con
ese error. Las pruebas de cada carpeta se ejecutan por separado.
"""

import argparse
import csv
import json
import os
import shutil
import socket
import subprocess
import sys
import time
from collections.abc import Callable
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
PROCESOS = "14-python-moderno/04-procesos-paralelos"
NOVEDADES_314 = "14-python-moderno/05-313-novedades"
NOVEDADES_315 = "14-python-moderno/06-315-novedades"
APIS = "15-apis"
HERRAMIENTAS = "17-herramientas-profesionales"

# Programas que reciben argumentos
ARGUMENTOS = {
    f"{SYS}/ver_datos.py": [VENTAS, "Web"],
    f"{SYS}/suma.py": [VENTAS],
    f"{SYS}/resumen.py": [VENTAS],
    "04-biblioteca-estandar/14-os/resumen.py": [VENTAS],
    "06-modulos-y-paquetes/03-argparse/ventas.py": ["resumen", "--mes", "2025-06"],
}
# Programas que leen sus ajustes de un fichero de ejemplo
CON_AJUSTES = {
    f"{DOTENV}/validar.py": f"{DOTENV}/.env.example",
    f"{APIS}/06-configuracion-secretos/arranque.py": f"{APIS}/06-configuracion-secretos/.env.example",
}
# Paquetes que se ejecutan con python -m: carpeta que los contiene, módulo y argumentos
PAQUETES = [
    (IMPORTAR, "tienda.aplicacion", []),
    (CREAR, "buzon", []),
    (f"{APIS}/09-cli-typer", "buzon", ["hoy", "--limite", "2"]),
]
# Visitan internet, abren un servidor que no termina o tienen avisos puestos a propósito
SOLO_COMPILAR = (
    "07-entornos-y-dependencias/07-ruff/demo/",
    f"{WEB}/05-beautiful-soup-autenticacion-acceso-a-recursos-protegidos/",
    f"{WEB}/06-beautiful-soup-combinacion-selenium/",
    f"{WEB}/07-web-scraping-para-ciencia-de-datos/",
    f"{APIS}/01-analisis-api-http/",
    f"{APIS}/02-api-httpx/nieve",
    f"{APIS}/02-api-httpx/ordesa.py",
    f"{APIS}/02-api-httpx/ruta.py",
    f"{APIS}/02-api-httpx/varios_dias.py",
)
# Los paquetes se importan, las pruebas las ejecuta pytest y el resto son los pasos intermedios de una lección
SOLO_COMPILAR_SI_TIENE = (
    "/practicas/practica_",
    "/tienda/",
    "/buzon/",
    "/tests/",
    "/diagnosticos/",
    "/tienda_local.py",
)
# Ejemplos que terminan con un error a propósito, con el texto que tiene que salir
FALLAN_A_PROPOSITO = {
    "10-tipos/02-dataclasses/pruebas.py": "FrozenInstanceError",
    f"{PROCESOS}/sin_main.py": "BrokenProcessPool",
    f"{NOVEDADES_314}/bucle.py": "RuntimeError",
    f"{NOVEDADES_315}/informe.py": "Uso: informe.py FICHERO",
    f"{NOVEDADES_315}/tarifas.py": "ValueError",
    f"{NOVEDADES_315}/tarifas_corregida.py": "'frozendict' object does not support item assignment",
    f"{APIS}/03-reintentos-api/probar_red.py": "404",
}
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
# Preguntan a la tienda local de su lección, que se abre en este ordenador
CON_TIENDA = (
    f"{APIS}/03-reintentos-api/con_tenacity.py",
    f"{APIS}/03-reintentos-api/probar_red.py",
    f"{APIS}/04-api-asincrona/a_la_vez.py",
    f"{APIS}/04-api-asincrona/con_tope.py",
    f"{APIS}/04-api-asincrona/fallos_a_la_vez.py",
    f"{APIS}/04-api-asincrona/uno_a_uno.py",
    f"{APIS}/05-respuesta-por-trozos/chat.py",
    f"{APIS}/08-logging-aplicaciones/consultar.py",
)
# Lo que ejecuta pytest: ruta y carpeta desde la que se importa el código
PRUEBAS = {
    "12-testing/01-testing-pytest": "12-testing/01-testing-pytest",
    "12-testing/02-testing-unittest": "12-testing/02-testing-unittest",
    f"{APIS}/01-analisis-api-http": f"{APIS}/01-analisis-api-http",
    f"{APIS}/02-api-httpx": f"{APIS}/02-api-httpx",
    f"{APIS}/07-testing-httpx": f"{APIS}/07-testing-httpx",
    f"{APIS}/09-cli-typer": f"{APIS}/09-cli-typer",
    f"{APIS}/10-modelo-ia-integracion": f"{APIS}/10-modelo-ia-integracion",
    f"{APIS}/plantillas": f"{APIS}/plantillas",
    f"{HERRAMIENTAS}/03-ty-proyecto": f"{HERRAMIENTAS}/03-ty-proyecto/src",
    f"{HERRAMIENTAS}/04-comprobaciones-commit": f"{HERRAMIENTAS}/04-comprobaciones-commit/src",
    # La prueba de esta lección falla a propósito: se ejecuta la corregida
    f"{HERRAMIENTAS}/05-integracion-continua/diagnosticos/test_pedido_corregido.py": f"{HERRAMIENTAS}/05-integracion-continua/src",
}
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


def con_servidor(orden: list[str], puerto: int, accion: Callable[[], str]) -> str:
    """Abre un servidor en este ordenador, hace algo con él y lo cierra."""
    servidor = subprocess.Popen(
        [sys.executable, *orden], cwd=RAIZ, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL
    )
    try:
        for _ in range(100):
            try:
                socket.create_connection(("127.0.0.1", puerto), timeout=1).close()
                break
            except OSError:
                time.sleep(0.2)
        else:
            return f"El servidor no ha abierto el puerto {puerto}"
        return accion()
    finally:
        servidor.terminate()
        servidor.wait()


def programa(ruta: str) -> str:
    """Ejecuta un programa con los argumentos, el teclado y los ajustes que necesita."""
    if ruta in CON_AJUSTES:
        return ejecutar(["-m", "dotenv", "-f", CON_AJUSTES[ruta], "run", "--", sys.executable, ruta])
    orden = [ruta, *ARGUMENTOS.get(ruta, [])]
    if ruta in CON_TIENDA:
        tienda = f"{ruta.rsplit('/', 1)[0]}/tienda_local.py"
        return con_servidor([tienda], 8010, lambda: ejecutar(orden))
    return ejecutar(orden, entrada(ruta))


def comprobar(fichero: Path, servidores: bool) -> tuple[str, str]:
    """Devuelve qué se ha hecho con un fichero y el error, si lo hay."""
    ruta = fichero.relative_to(RAIZ).as_posix()
    if ruta.startswith(SOLO_COMPILAR) or any(parte in ruta for parte in SOLO_COMPILAR_SI_TIENE):
        return "compila", compilar(fichero)
    if ruta.startswith(CON_SERVIDOR) and not servidores:
        return "compila", compilar(fichero)
    if fichero.suffix == ".ipynb":
        for carpeta in CON_WEB_LOCAL:
            if ruta.startswith(f"{carpeta}/"):
                web = ["-m", "http.server", "8731", "--bind", "127.0.0.1", "--directory", f"{carpeta}/web"]
                return "ejecuta", con_servidor(web, 8731, lambda: cuaderno(ruta))
        return "ejecuta", cuaderno(ruta)
    error = programa(ruta)
    if ruta in FALLAN_A_PROPOSITO:
        esperado = FALLAN_A_PROPOSITO[ruta]
        return "ejecuta", "" if esperado in error else f"Tenía que terminar con {esperado}\n{error}"
    return "ejecuta", error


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
        if f.suffix in {".py", ".ipynb"} and not {".venv", ".ipynb_checkpoints"} & set(f.parts)
    ]
    ficheros.sort(key=lambda f: (f.parent.as_posix(), f.name not in PRIMERO, f.name))

    fallos = 0
    cuenta = {"ejecuta": 0, "compila": 0, "prueba": 0}

    def apuntar(accion: str, nombre: str, error: str) -> None:
        nonlocal fallos
        cuenta[accion] += 1
        fallos += bool(error)
        print(f"{'FALLA' if error else 'bien '} {accion} {nombre}", flush=True)
        if error:
            print(error)

    for fichero in ficheros:
        accion, error = comprobar(fichero, opciones.servidores)
        apuntar(accion, fichero.relative_to(RAIZ).as_posix(), error)
    for carpeta, modulo, argumentos in PAQUETES:
        if (RAIZ / carpeta).parent in carpetas:
            error = ejecutar(["-m", modulo, *argumentos], PYTHONPATH=str(RAIZ / carpeta))
            apuntar("ejecuta", " ".join(["python -m", modulo, *argumentos]), error)
    for ruta, codigo in PRUEBAS.items():
        if RAIZ / ruta.split("/")[0] in carpetas:
            apuntar("prueba", ruta, ejecutar(["-m", "pytest", "-q", ruta], PYTHONPATH=str(RAIZ / codigo)))

    print(
        f"\n{cuenta['ejecuta']} ejecutados, {cuenta['prueba']} carpetas de pruebas, "
        f"{cuenta['compila']} solo compilados, {fallos} con fallos"
    )
    return 1 if fallos else 0


if __name__ == "__main__":
    sys.exit(main())
