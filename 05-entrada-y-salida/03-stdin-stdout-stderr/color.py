import sys

# Verificar si estamos en un terminal interactivo
if sys.stdout.isatty():
    print("La salida está conectada a un terminal interactivo")
    # Podemos usar códigos ANSI para colorear la salida
    print("\033[31mTexto en rojo\033[0m")
    print("\033[1;32mTexto en verde brillante\033[0m")
else:
    print("La salida está redirigida a un archivo o tubería")
    # Evitamos usar códigos de color que ensuciarían la salida
