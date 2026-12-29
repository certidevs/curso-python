"""Qué mensajes corren prisa y en qué orden se contestan."""


def es_urgente(mensaje):
    """Dice si un mensaje corre prisa."""
    return mensaje["urgencia"] == "alta"


def ordenar(mensajes):
    """Pone los urgentes delante y, dentro de cada grupo, los ordena por hora."""
    return sorted(mensajes, key=lambda mensaje: (not es_urgente(mensaje), mensaje["fecha"]))
