from pydantic import BaseModel, ConfigDict, Field, ValidationError, computed_field


class Linea(BaseModel):
    model_config = ConfigDict(extra="forbid", str_strip_whitespace=True)

    producto: str
    unidades: int = Field(gt=0)
    precio: float = Field(gt=0)

    @computed_field
    @property
    def total(self) -> float:
        return self.unidades * self.precio


linea = Linea(producto="  Bastones  ", unidades=2, precio=15.75)
print(linea.model_dump())

# En la lección esta línea falla con ValidationError; aquí se captura el error.
try:
    Linea(producto="Bastones", unidades=2, precio=15.75, color="rojo")
except ValidationError as error:
    print(f"{type(error).__name__}: {error.errors()[0]['loc']} -> {error.errors()[0]['msg']}")
