"""Práctica 1: construye un paquete Python propio llamado catalogo.

La comprobación crea una carpeta temporal y llama a tus funciones para generar
los cuatro ficheros del paquete `catalogo/` dentro de esa carpeta:

    catalogo/
      __init__.py    -> reexporta leer_productos y contar_por_categoria con __all__
      datos.py       -> función leer_productos(ruta) que lee un CSV con csv.DictReader
      calculos.py    -> función contar_por_categoria(productos) que devuelve un dict
      __main__.py    -> ejecuta el conteo sobre datos/productos.csv e imprime cada
                        categoría con el formato "<categoria>: <cantidad>"

Reglas:
- En `__init__.py` usa importaciones relativas (`.datos` y `.calculos`) y define
  `__all__ = ["contar_por_categoria", "leer_productos"]`.
- Importar `catalogo` o sus módulos no debe imprimir nada en pantalla.
- Ejecutar `python -m catalogo` desde la carpeta padre debe mostrar las categorías
  ordenadas alfabéticamente y salir con código 0.

Ejecuta desde la raíz del repositorio:

    uv run python 06-modulos-y-paquetes/practicas/practica_1.py

La solución está en soluciones/practica_1_resuelta.py.
"""

import io
import subprocess
import sys
import tempfile
from contextlib import redirect_stdout
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[2]
PRODUCTOS_CSV = RAIZ / "datos" / "productos.csv"


def codigo_init() -> str:
    """Devuelve el contenido de catalogo/__init__.py."""
    raise NotImplementedError


def codigo_datos() -> str:
    """Devuelve el contenido de catalogo/datos.py."""
    raise NotImplementedError


def codigo_calculos() -> str:
    """Devuelve el contenido de catalogo/calculos.py."""
    raise NotImplementedError


def codigo_main() -> str:
    """Devuelve el contenido de catalogo/__main__.py."""
    raise NotImplementedError


def comprobar(generador_init, generador_datos, generador_calculos, generador_main) -> None:
    with tempfile.TemporaryDirectory() as temporal:
        paquete = Path(temporal) / "catalogo"
        paquete.mkdir()
        (paquete / "__init__.py").write_text(generador_init(), encoding="utf-8")
        (paquete / "datos.py").write_text(generador_datos(), encoding="utf-8")
        (paquete / "calculos.py").write_text(generador_calculos(), encoding="utf-8")
        (paquete / "__main__.py").write_text(generador_main(), encoding="utf-8")

        datos_tmp = Path(temporal) / "datos"
        datos_tmp.mkdir()
        (datos_tmp / "productos.csv").write_text(
            PRODUCTOS_CSV.read_text(encoding="utf-8"),
            encoding="utf-8",
        )

        # 1. Importar no imprime nada y expone exactamente __all__
        sys.path.insert(0, temporal)
        try:
            sys.modules.pop("catalogo", None)
            sys.modules.pop("catalogo.datos", None)
            sys.modules.pop("catalogo.calculos", None)
            salida_import = io.StringIO()
            with redirect_stdout(salida_import):
                import importlib

                catalogo = importlib.import_module("catalogo")
            assert salida_import.getvalue() == "", "Importar el paquete no debe imprimir nada"
            assert sorted(catalogo.__all__) == ["contar_por_categoria", "leer_productos"], (
                "Revisa __all__ en catalogo/__init__.py"
            )
            filas = catalogo.leer_productos(datos_tmp / "productos.csv")
            conteo = catalogo.contar_por_categoria(filas)
            assert len(filas) == 36, f"Se esperaban 36 productos, salieron {len(filas)}"
            assert conteo["Calzado"] == 6, f"Calzado debería tener 6 productos: {conteo}"
            assert sum(conteo.values()) == 36, "La suma del conteo debe ser 36"
        finally:
            sys.path.remove(temporal)
            for nombre in [k for k in sys.modules if k == "catalogo" or k.startswith("catalogo.")]:
                sys.modules.pop(nombre, None)

        # 2. Ejecutar el paquete con python -m catalogo
        resultado = subprocess.run(
            [sys.executable, "-m", "catalogo"],
            cwd=temporal,
            capture_output=True,
            text=True,
        )
        assert resultado.returncode == 0, f"python -m catalogo falló: {resultado.stderr}"
        lineas = [linea.strip() for linea in resultado.stdout.strip().splitlines() if linea.strip()]
        assert lineas[0].startswith("Acampada: "), f"Primera línea esperada ordenada: {lineas}"
        assert "Calzado: 6" in lineas, f"Falta 'Calzado: 6' en la salida: {lineas}"

        # 3. Verificar que __init__.py usa importaciones relativas
        texto_init = (paquete / "__init__.py").read_text(encoding="utf-8")
        assert "from .datos import" in texto_init, "Usa importación relativa 'from .datos import'"
        assert "from .calculos import" in texto_init, "Usa importación relativa 'from .calculos import'"

    print("Práctica superada: el paquete catalogo funciona y se ejecuta con python -m")


if __name__ == "__main__":
    comprobar(codigo_init, codigo_datos, codigo_calculos, codigo_main)
