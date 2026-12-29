"""Solución de la práctica 2: validación de pedidos y esquema JSON con Pydantic.

uv run python 10-tipos/practicas/soluciones/practica_2_resuelta.py
"""

import sys
from datetime import date
from pathlib import Path

from pydantic import (
    BaseModel,
    ConfigDict,
    Field,
    computed_field,
    field_validator,
    model_validator,
)

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from practica_2 import comprobar


class LineaPedido(BaseModel):
    model_config = ConfigDict(extra="forbid", str_strip_whitespace=True)

    producto: str = Field(min_length=1)
    unidades: int = Field(gt=0)
    precio: float = Field(gt=0)

    @field_validator("precio", mode="before")
    @classmethod
    def coma_decimal(cls, valor: object) -> object:
        if isinstance(valor, str):
            return valor.replace(",", ".")
        return valor

    @computed_field
    @property
    def subtotal(self) -> float:
        return round(self.unidades * self.precio, 2)


class Pedido(BaseModel):
    pedido_id: str = Field(pattern=r"^\d{5}$")
    creado: date
    enviado: date | None = None
    observaciones: str | None
    lineas: list[LineaPedido] = Field(min_length=1)

    @model_validator(mode="after")
    def fechas_en_orden(self) -> "Pedido":
        if self.enviado is not None and self.enviado < self.creado:
            raise ValueError("la fecha de envío no puede ser anterior a la de creación")
        return self

    @computed_field
    @property
    def total(self) -> float:
        return round(sum(linea.subtotal for linea in self.lineas), 2)


def validar_pedido(texto_json: str) -> Pedido:
    return Pedido.model_validate_json(texto_json)


def esquema_pedido() -> dict:
    return Pedido.model_json_schema()


if __name__ == "__main__":
    comprobar(validar_pedido, esquema_pedido)
