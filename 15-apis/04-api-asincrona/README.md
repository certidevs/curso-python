# Varias consultas a la vez

Los mismos 20 pedidos preguntados de uno en uno, todos a la vez y con un tope. Abre primero la tienda en otra terminal:

```bash
uv run python 15-apis/04-api-asincrona/tienda_local.py
```

Y compara los tiempos:

```bash
uv run python 15-apis/04-api-asincrona/uno_a_uno.py
uv run python 15-apis/04-api-asincrona/a_la_vez.py
uv run python 15-apis/04-api-asincrona/con_tope.py
```

`fallos_a_la_vez.py` enseña qué pasa cuando uno de los pedidos no existe. `sin_await.py` no necesita la tienda y deja un aviso a propósito: la corrutina no se llega a esperar.
