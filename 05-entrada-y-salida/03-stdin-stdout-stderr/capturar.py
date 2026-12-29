import contextlib
import io

# Capturamos la salida estándar
with contextlib.redirect_stdout(io.StringIO()) as salida:
    print("Este texto será capturado")
    print("Este también")

# Obtenemos el contenido capturado
contenido = salida.getvalue()
print(f"Contenido capturado: {contenido}")
