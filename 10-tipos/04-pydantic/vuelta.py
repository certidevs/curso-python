from buzon.formulario import Envio

datos = {
    "id": 1,
    "recibido": "2026-01-02T08:05:00",
    "nombre": "Lucía Vega",
    "correo": "lucia@ejemplo.com",
    "texto": "¿Lo cambio en Oviedo?",
}
envio = Envio.model_validate(datos)
print(envio.model_dump(include={"id", "recibido"}))
print(envio.model_dump(mode="json", include={"id", "recibido"}))
print(envio.model_dump_json(exclude={"recibido"}, exclude_none=True))
