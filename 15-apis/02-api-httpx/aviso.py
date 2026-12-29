import httpx2

aviso = httpx2.Request(
    "POST",
    "https://api.transportista.example/avisos",
    headers={"Authorization": "Bearer clave-de-prueba"},
    json={"pedido_id": "56266", "texto": "No entregar hoy"},
)
print(aviso.method, aviso.url)
print(aviso.headers["content-type"])
print(aviso.content.decode())
