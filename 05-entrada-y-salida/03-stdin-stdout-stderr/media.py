import sys

# Procesamiento eficiente de grandes volúmenes de datos
total = 0
contador = 0

print("Introduce números (uno por línea):")
for linea in sys.stdin:
    try:
        numero = float(linea.strip())
        total += numero
        contador += 1
    except ValueError:
        print(f"Ignorando valor no numérico: {linea.strip()}", file=sys.stderr)

if contador > 0:
    print(f"Media de {contador} números: {total/contador:.2f}")
else:
    print("No se introdujeron números válidos")
