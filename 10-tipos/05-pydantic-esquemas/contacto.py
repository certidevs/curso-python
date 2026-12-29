from pydantic import BaseModel, ValidationError


class Contacto(BaseModel):
    nombre: str
    telefono: str | None
    pedido_id: str | None = None


print("Obligatorios:", Contacto.model_json_schema()["required"])

# En la lección esta línea falla con ValidationError porque telefono no tiene valor por defecto.
try:
    Contacto(nombre="Lucía")
except ValidationError as error:
    print(f"{type(error).__name__}: {error.errors()[0]['loc']} -> {error.errors()[0]['msg']}")
