# Chuleta de módulos, paquetes, argparse y depuración

## Importar módulos y paquetes

| Qué quieres | Cómo se escribe |
|---|---|
| Importar un módulo entero | `import indicadores` y `indicadores.coste_envio(Decimal("46.62"))` |
| Importar un nombre concreto | `from indicadores import coste_envio` |
| Dar un alias local | `import math as m` o `from math import cos as coseno` |
| Importar desde el mismo paquete | `from .datos import leer_ventas` |
| Importar desde un paquete hermano | `from ..infraestructura.memoria import guardar` |
| Ver qué fichero se ha cargado | `print(statistics.__file__)` |
| Ejecutar un módulo instalado | `uv run python -m http.server` |
| Ejecutar un paquete entero | `uv run python -m tienda` (busca `__main__.py`) |
| Proteger código de ejecución | `if __name__ == "__main__":` |
| Definir la interfaz pública | `__all__ = ["leer_ventas", "ordenar_por_importe"]` en `__init__.py` |
| Recargar cambios en cuadernos | `%load_ext autoreload` y `%autoreload 2` |

No llames a tus ficheros `csv.py`, `json.py`, `random.py` ni `statistics.py`: tapan los módulos de la biblioteca estándar.

## Programa de terminal con argparse

| Pieza | Cómo se escribe |
|---|---|
| Crear el analizador | `parser = argparse.ArgumentParser(description="...")` |
| Abrir grupo de subórdenes | `sub = parser.add_subparsers(dest="orden", required=True)` |
| Añadir una suborden | `p = sub.add_parser("resumen", help="...")` |
| Argumento posicional | `p.add_argument("destino", type=Path, help="...")` |
| Opción con validación propia | `p.add_argument("--mes", type=mes, metavar="AAAA-MM")` |
| Restringir valores válidos | `p.add_argument("--canal", choices=["Tienda", "Web", "App"])` |
| Asociar función a suborden | `p.set_defaults(funcion=resumen)` y `args.funcion(args)` |
| Avisar de un valor inválido | `raise argparse.ArgumentTypeError("...")` |

| Código de salida | Significado |
|---|---|
| `0` | Todo ha ido bien o has pedido `--help` |
| `1` | Problema detectado por tu programa (`sys.exit("mensaje")`) |
| `2` | Orden mal escrita, argumento ausente o valor rechazado |

## Depurar en VS Code y en pdb

| Acción | VS Code | `pdb` (con `breakpoint()`) |
|---|---|---|
| Seguir hasta el siguiente punto | `F5` | `c` |
| Avanzar una línea sin entrar | `F10` | `n` |
| Entrar en la función | `F11` | `s` |
| Ver el valor de una expresión | Panel *Variables* o *Debug Console* | `p expresión` |
| Salir del depurador | `Shift+F5` | `q` (responde `y`) |

Acuérdate de quitar `breakpoint()` cuando termines de corregir el error.
