"""Leer un mensaje de error: cada bloque falla a propósito y el script imprime el tipo del error y su motivo.

Desde la raíz del repositorio:

    uv run python 02-sintaxis/06-leer-errores/leer_errores.py"""


try:
    importe_total = 46.5 * 2
    print("Importe total:", importe_totl)
except Exception as error:
    print(type(error).__name__, "->", error)

try:
    importe = 93.0
    print("Importe: " + importe)
except Exception as error:
    print(type(error).__name__, "->", error)

try:
    precio = float("18,90 €")
except Exception as error:
    print(type(error).__name__, "->", error)

codigo = '''importe = 93.0
if importe > 60
    gastos = 0'''
try:
    exec(codigo)
except SyntaxError as error:
    print(type(error).__name__, "->", error)

try:
    pedidos = 0
    media = 93.0 / pedidos
    print("Media por pedido:", media)
except Exception as error:
    print(type(error).__name__, "->", error)

unidades = "2"
print("Con número:", 2 * 3)
print("Con texto:", unidades * 3)
print("Tipo:", type(unidades))
