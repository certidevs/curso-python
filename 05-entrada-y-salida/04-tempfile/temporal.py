import tempfile

# Crear un archivo temporal
with tempfile.TemporaryFile() as temp_file:
    # Escribir datos en el archivo
    temp_file.write(b"Datos temporales de prueba")

    # Volver al inicio del archivo para leerlo
    temp_file.seek(0)

    # Leer los datos
    data = temp_file.read()
    print(data)  # b'Datos temporales de prueba'

# Al salir del bloque 'with', el archivo se cierra y elimina automáticamente
