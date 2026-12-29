import tempfile

# Crear un archivo temporal en memoria (hasta 1024 bytes)
with tempfile.SpooledTemporaryFile(max_size=1024) as temp:
    # Escribir menos de 1024 bytes: se mantiene en memoria
    temp.write("Datos pequeños".encode("utf-8"))
    temp.seek(0)
    print(f"Datos en memoria: {temp.read().decode('utf-8')}")

    # Escribir más de 1024 bytes para forzar el volcado a disco
    temp.write(b"x" * 1500)

    # Leer de nuevo para verificar que los datos siguen accesibles
    temp.seek(0)
    contenido = temp.read()
    print(f"Total de bytes almacenados: {len(contenido)}")
