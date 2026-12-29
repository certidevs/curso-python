"""Práctica 2: validación de pedidos y esquema JSON con Pydantic.

Construye dos modelos de Pydantic para validar pedidos que llegan en JSON:

1. `LineaPedido(BaseModel)`:
   - `model_config = ConfigDict(extra="forbid", str_strip_whitespace=True)`
   - `producto: str = Field(min_length=1)`
   - `unidades: int = Field(gt=0)`
   - `precio: float = Field(gt=0)` con un `field_validator` (`mode="before"`) que
     acepte también textos con coma decimal española como `"12,50"`.
   - Campo calculado (`@computed_field @property`) `subtotal -> float` con
     `round(self.unidades * self.precio, 2)`.

2. `Pedido(BaseModel)`:
   - `pedido_id: str = Field(pattern=r"^\\d{5}$")`
   - `creado: date`
   - `enviado: date | None = None`
   - `observaciones: str | None` (obligatorio, pero admite `None`)
   - `lineas: list[LineaPedido] = Field(min_length=1)`
   - Un `model_validator(mode="after")` que rechace (`ValueError`) cualquier
     pedido donde `enviado` sea anterior a `creado`.
   - Campo calculado `total -> float`: suma redondeada a dos decimales de los
     subtotales de `lineas`.

3. `validar_pedido(texto_json: str) -> Pedido`: valida el JSON y devuelve el
   modelo `Pedido`.

Ejecuta desde la raíz del repositorio:

    uv run python 10-tipos/practicas/practica_2.py

La solución está en soluciones/practica_2_resuelta.py.
"""

from pydantic import BaseModel, ValidationError


def validar_pedido(texto_json: str) -> BaseModel:
    """Valida un JSON de pedido y devuelve una instancia de Pedido."""
    raise NotImplementedError


def esquema_pedido() -> dict:
    """Devuelve Pedido.model_json_schema()."""
    raise NotImplementedError


def comprobar(fn_validar, fn_esquema) -> None:
    # 1. Pedido válido con precio en formato español y espacios extra
    json_valido = """
    {
      "pedido_id": "56201",
      "creado": "2026-01-10",
      "enviado": "2026-01-12",
      "observaciones": null,
      "lineas": [
        {"producto": "  Taza Brújula  ", "unidades": 2, "precio": "12,50"},
        {"producto": "Mapa Ordesa", "unidades": 1, "precio": 8.0}
      ]
    }
    """
    pedido = fn_validar(json_valido)
    volcado = pedido.model_dump()
    assert volcado["lineas"][0]["producto"] == "Taza Brújula", "Debe recortar espacios"
    assert volcado["lineas"][0]["subtotal"] == 25.0, "Falta el campo calculado subtotal"
    assert volcado["total"] == 33.0, f"Total incorrecto: {volcado['total']}"

    # 2. Esquema: observaciones es obligatorio aunque admita None; enviado se puede omitir
    esquema = fn_esquema()
    assert "observaciones" in esquema["required"], (
        "observaciones: str | None sin valor por defecto debe estar en required"
    )
    assert "enviado" not in esquema["required"], "enviado lleva = None, no es obligatorio"

    # 3. Campo extra rechazado
    json_extra = """
    {
      "pedido_id": "56202",
      "creado": "2026-01-10",
      "observaciones": "ok",
      "lineas": [{"producto": "Gorro", "unidades": 1, "precio": 10.0, "color": "rojo"}]
    }
    """
    try:
        fn_validar(json_extra)
        raise AssertionError("Debía rechazar el campo extra 'color'")
    except ValidationError:
        pass

    # 4. Fecha de envío anterior a la creación
    json_fechas = """
    {
      "pedido_id": "56203",
      "creado": "2026-01-10",
      "enviado": "2026-01-05",
      "observaciones": null,
      "lineas": [{"producto": "Gorro", "unidades": 1, "precio": 10.0}]
    }
    """
    try:
        fn_validar(json_fechas)
        raise AssertionError("Debía rechazar enviado anterior a creado")
    except ValidationError:
        pass

    # 5. pedido_id sin 5 cifras
    json_id = """
    {
      "pedido_id": "123",
      "creado": "2026-01-10",
      "observaciones": null,
      "lineas": [{"producto": "Gorro", "unidades": 1, "precio": 10.0}]
    }
    """
    try:
        fn_validar(json_id)
        raise AssertionError("Debía rechazar pedido_id que no tenga 5 cifras")
    except ValidationError:
        pass

    # 6. Falta observaciones (aunque admita None)
    json_sin_obs = """
    {
      "pedido_id": "56204",
      "creado": "2026-01-10",
      "lineas": [{"producto": "Gorro", "unidades": 1, "precio": 10.0}]
    }
    """
    try:
        fn_validar(json_sin_obs)
        raise AssertionError("Debía exigir el campo observaciones aunque admita None")
    except ValidationError:
        pass

    print("Práctica superada: modelos Pydantic, validadores y esquema verificados")


if __name__ == "__main__":
    comprobar(validar_pedido, esquema_pedido)
