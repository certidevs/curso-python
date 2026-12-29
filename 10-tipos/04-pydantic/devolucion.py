from datetime import date

from pydantic import BaseModel, ValidationError, model_validator


class Devolucion(BaseModel):
    comprado: date
    devuelto: date

    @model_validator(mode="after")
    def en_orden(self) -> "Devolucion":
        if self.devuelto < self.comprado:
            raise ValueError("la devolución es anterior a la compra")
        return self


# En la lección esta línea falla con ValidationError; aquí se captura el error.
try:
    Devolucion(comprado="2026-01-10", devuelto="2026-01-02")
except ValidationError as error:
    print(f"{type(error).__name__}: {error.errors()[0]['msg']}")
