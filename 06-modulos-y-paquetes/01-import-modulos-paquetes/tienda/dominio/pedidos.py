from ..infraestructura.memoria import guardar


def registrar(identificador, importe):
    guardar({"id": identificador, "importe": importe})
