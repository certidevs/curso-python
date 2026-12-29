import tempfile
from pathlib import Path

# En el curso esta llamada falla a propósito; aquí se captura el error.
try:
    with tempfile.NamedTemporaryFile("w", encoding="utf-8", dir=".") as temporal:
        temporal.write("Informe nuevo\n")
        temporal.close()
        Path(temporal.name).replace("informe.txt")
except FileNotFoundError as error:
    print(type(error).__name__, "->", error)
