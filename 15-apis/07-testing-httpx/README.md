# Probar sin usar la red

Las pruebas del buzón entero: el clasificador, las reglas, el formulario, los ajustes y los reintentos. `MockTransport` contesta con respuestas escritas a mano, y las esperas se apuntan en una lista en vez de esperar.

```bash
uv run pytest 15-apis/07-testing-httpx
```

No hace falta abrir la tienda ni tener conexión.
