"""Práctica 1: type hints, Literal, TypedDict y protocolos comprobados con ty.

Completa las clases y funciones sin cambiar sus nombres:

1. `Canal = Literal["Web", "App", "Tienda"]`.
2. `ResumenLinea(TypedDict)` con `producto: str`, `canal: Canal` e `importe: float`.
3. `Tarifario(Protocol)` marcado con `@runtime_checkable` que declara:
   `def descuento(self, canal: Canal) -> float: ...`
4. `TarifarioEstandar`: clase que NO hereda de `Tarifario` y devuelve `0.05` para
   `"App"`, `0.0` para `"Web"` y `0.10` para `"Tienda"`.
5. `calcular_resumen(producto, canal, precio, unidades, tarifario)`: devuelve un
   `ResumenLinea` con el importe neto redondeado a dos decimales aplicando el
   descuento que devuelve `tarifario.descuento(canal)`.

La comprobación prueba el comportamiento en ejecución, comprueba `isinstance` con
`@runtime_checkable` y ejecuta `ty check` sobre el fichero que estás lanzando.

Ejecuta desde la raíz del repositorio:

    uv run python 10-tipos/practicas/practica_1.py

La solución está en soluciones/practica_1_resuelta.py.
"""

import shutil
import subprocess
import sys
from pathlib import Path
from typing import Literal, Protocol, TypedDict, runtime_checkable

Canal = Literal["Web", "App", "Tienda"]


class ResumenLinea(TypedDict):
    producto: str
    canal: Canal
    importe: float


@runtime_checkable
class Tarifario(Protocol):
    def descuento(self, canal: Canal) -> float: ...


class TarifarioEstandar:
    def descuento(self, canal: Canal) -> float:
        raise NotImplementedError


def calcular_resumen(
    producto: str,
    canal: Canal,
    precio: float,
    unidades: int,
    tarifario: Tarifario,
) -> ResumenLinea:
    """Devuelve un ResumenLinea aplicando el descuento del tarifario."""
    raise NotImplementedError


def comprobar(tarifario: Tarifario, fn_resumen, fichero: Path) -> None:
    assert isinstance(tarifario, Tarifario), "La clase debe cumplir el protocolo Tarifario"
    assert Tarifario not in type(tarifario).__bases__, "Con tipado estructural no hace falta heredar de Tarifario"

    assert tarifario.descuento("Web") == 0.0
    assert tarifario.descuento("App") == 0.05
    assert tarifario.descuento("Tienda") == 0.10

    r_app = fn_resumen("Botas Ordesa", "App", 100.0, 2, tarifario)
    assert r_app == {"producto": "Botas Ordesa", "canal": "App", "importe": 190.0}, f"Resultado inesperado: {r_app}"
    r_web = fn_resumen("Frontal", "Web", 25.9, 1, tarifario)
    assert r_web == {"producto": "Frontal", "canal": "Web", "importe": 25.9}
    r_tienda = fn_resumen("Bastones", "Tienda", 30.0, 3, tarifario)
    assert r_tienda == {"producto": "Bastones", "canal": "Tienda", "importe": 81.0}

    ty = shutil.which("ty") or str(Path(sys.executable).parent / "ty")
    assert Path(ty).exists(), "ty debe estar instalado en el entorno"
    r_ty = subprocess.run([ty, "check", str(fichero)], capture_output=True, text=True)
    assert r_ty.returncode == 0, f"ty check encontró problemas:\n{r_ty.stdout}\n{r_ty.stderr}"

    print("Práctica superada: tipos, protocolo estructural y ty check en verde")


if __name__ == "__main__":
    comprobar(TarifarioEstandar(), calcular_resumen, Path(__file__).resolve())
