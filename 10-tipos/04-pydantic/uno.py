from pathlib import Path

from pydantic import ValidationError

from buzon.formulario import Envio

lineas = Path("datos/formulario.jsonl").read_text(encoding="utf-8").splitlines()

bueno = Envio.model_validate_json(lineas[0])
print(bueno.nombre, bueno.valoracion)
print(repr(bueno.recibido))

# En la lección la tercera línea falla con ValidationError; aquí se captura el error.
try:
    Envio.model_validate_json(lineas[2])
except ValidationError as error:
    print(f"{type(error).__name__}: {error.errors()[0]['loc']} -> {error.errors()[0]['msg']}")
