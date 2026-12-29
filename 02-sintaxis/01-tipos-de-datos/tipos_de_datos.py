"""Tipos de datos: números, texto y booleanos.

Desde la raíz del repositorio:

    uv run python 02-sintaxis/01-tipos-de-datos/tipos_de_datos.py"""


ciudad = " VALENCIA "
precio = "18,90 €"
print("Caracteres de la ciudad:", len(ciudad))
print("Tipo del precio:", type(precio))

ciudad_limpia = ciudad.strip().capitalize()
print("Ciudad limpia:", ciudad_limpia)
print("Caracteres:", len(ciudad_limpia))

producto = "Mapa plegable Pirineos"
print("Pirineos" in producto)
print(producto.split(" "))

precio = "18,90 €"
sin_simbolo = precio.replace(" €", "")
con_punto = sin_simbolo.replace(",", ".")
importe = float(con_punto)
print("Dos unidades:", importe * 2)

print(int("42") + 1)
print(int(3.9))
print(str(42) + " unidades")
print(list("Mapa"))
print(int(True))

importe = 83.7
total = 1234.5
porcentaje = 0.185
producto = "Mapa"
print(f"Total con miles: {total:,.2f}")
print(f"Importe: {importe:.2f} €")
print(f"Porcentaje: {porcentaje:.1%}")
print(f"|{producto:<12}|{importe:>8.2f}|")

ciudad = " VALENCIA "
ciudad.strip()
print("Caracteres:", len(ciudad))
