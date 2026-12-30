"""Práctica 1: ficha de producto con precio validado.

Crea la clase `ProductoFicha` con estas reglas:

1. `categoria` es un atributo de clase con valor `"General"`.
2. El constructor recibe `nombre` y `precio` y guarda el nombre en `_nombre`.
3. `nombre` es una propiedad de solo lectura.
4. `precio` es una propiedad `Decimal`. Su setter rechaza valores negativos con
   `ValueError("El precio no puede ser negativo")` y no cambia el valor anterior.
5. `con_iva(porcentaje)` devuelve el precio multiplicado por `1 + porcentaje`.
   El porcentaje puede llegar como texto.

Ejecuta desde la raíz del repositorio:

    uv run python 08-objetos/practicas/practica_1.py

La solución está en soluciones/practica_1_resuelta.py."""

from decimal import Decimal


class ProductoFicha:
    categoria = "General"

    def __init__(self, nombre, precio):
        raise NotImplementedError("Completa el constructor de ProductoFicha")

    @property
    def nombre(self):
        raise NotImplementedError("Completa la propiedad nombre")

    @property
    def precio(self):
        raise NotImplementedError("Completa la propiedad precio")

    @precio.setter
    def precio(self, nuevo_precio):
        raise NotImplementedError("Completa el setter de precio")

    def con_iva(self, porcentaje):
        raise NotImplementedError("Completa con_iva")


def comprobar(ProductoFicha) -> None:
    producto = ProductoFicha("Cantimplora Cinca", "10.00")
    assert producto.nombre == "Cantimplora Cinca", "El nombre no se ha guardado"
    assert producto.precio == Decimal("10.00"), "El precio debe ser Decimal"
    assert ProductoFicha.categoria == "General", "Falta el atributo de clase"
    assert producto.categoria == "General", "Los objetos deben leer la categoría"
    assert producto.con_iva("0.20") == Decimal("12.00"), "El IVA está mal calculado"

    try:
        producto.precio = "-1"
    except ValueError as error:
        assert str(error) == "El precio no puede ser negativo", "El mensaje debe explicar el error"
    else:
        raise AssertionError("Un precio negativo debe ser rechazado")
    assert producto.precio == Decimal("10.00"), "El precio anterior debe conservarse"

    try:
        producto.nombre = "Otro nombre"
    except AttributeError:
        pass
    else:
        raise AssertionError("El nombre es de solo lectura")

    print("Práctica superada: ficha de producto con precio validado")


if __name__ == "__main__":
    comprobar(ProductoFicha)
