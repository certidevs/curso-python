import sys


def procesar_archivo(nombre):
    try:
        with open(nombre, "r", encoding="utf-8") as f:
            return len(f.readlines())
    except FileNotFoundError:
        print(f"ERROR: No se encontró el archivo '{nombre}'", file=sys.stderr)
        return 0


# Uso
archivos = ["datos/productos.csv", "noexiste.txt", "datos/ventas_semana.csv"]
for archivo in archivos:
    lineas = procesar_archivo(archivo)
    print(f"El archivo {archivo} tiene {lineas} líneas")
