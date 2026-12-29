from decimal import Decimal

from correo import enviar_correo
from pedidos import calcular_total


def confirmar_pedido(destino: str, pedido_id: int, subtotal: Decimal) -> Decimal:
    total = calcular_total(subtotal)
    asunto = f"Pedido {pedido_id}"
    cuerpo = f"Total: {total:.2f} €"
    enviar_correo(destino, asunto, cuerpo)
    return total
