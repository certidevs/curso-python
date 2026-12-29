from buzon import es_urgente, leer_csv

mensajes = leer_csv("datos/mensajes.csv")
print(sum(es_urgente(mensaje) for mensaje in mensajes), "urgentes de", len(mensajes))
