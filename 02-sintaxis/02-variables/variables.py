"""Variables y números: nombres, tipos y redondeo al final.

Desde la raíz del repositorio:

    uv run python 02-sintaxis/02-variables/variables.py"""


precio = 46.5
unidades = 2
importe_sin_descuento = precio * unidades
print("Importe sin descuento:", importe_sin_descuento)

print("unidades:", type(unidades))
print("precio:", type(precio))

cajas = 50 // 12
sueltos = 50 % 12
print("Cajas completas:", cajas)
print("Bastones sueltos:", sueltos)

descuento = 0.1
importe_con_descuento = precio * unidades * (1 - descuento)
print("Con el 10 %:", importe_con_descuento)

print(0.1 + 0.2)

esterilla = 39.95 * 1 * (1 - 0.1)
forro = 49.95 * 1 * (1 - 0.1)
print("Sin redondear:", esterilla + forro)
print("Redondeado al final:", round(esterilla + forro, 2))
print("Redondeado en cada producto:", round(esterilla, 2) + round(forro, 2))

descuento = 10
importe_con_descuento = precio * unidades * (1 - descuento)
print("Con el descuento:", importe_con_descuento)
