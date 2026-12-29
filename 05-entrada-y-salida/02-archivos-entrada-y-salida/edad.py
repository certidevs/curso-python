texto = input("Edad: ")

try:
    edad = int(texto)
except ValueError:
    print("Escribe la edad con un número entero")
else:
    print(f"Edad registrada: {edad}")
