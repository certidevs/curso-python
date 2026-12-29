import json
import sys


def procesar_json():
    """Lee un JSON de stdin y escribe una versión procesada en stdout."""
    try:
        # Leer JSON de la entrada estándar
        datos = json.load(sys.stdin)

        # Procesar los datos (extraer solo ciertos campos)
        resultado = []
        for item in datos:
            if "nombre" in item and "edad" in item:
                resultado.append({
                    "nombre": item["nombre"].upper(),
                    "es_adulto": item["edad"] >= 18,
                })

        # Escribir el resultado en la salida estándar
        json.dump(resultado, sys.stdout, indent=2)
        sys.stdout.write("\n")  # Añadir salto de línea final

    except json.JSONDecodeError as e:
        print(f"Error al decodificar JSON: {e}", file=sys.stderr)
        sys.exit(1)


procesar_json()
