# Reintentar cuando toca

`buzon/red.py` repite las peticiones que pueden salir bien la siguiente vez y respeta la espera que pide el servidor. `con_tenacity.py` hace lo mismo con una biblioteca.

Abre la tienda en una terminal:

```bash
uv run python 15-apis/03-reintentos-api/tienda_local.py
```

Y pregunta desde otra:

```bash
uv run python 15-apis/03-reintentos-api/probar_red.py
uv run python 15-apis/03-reintentos-api/con_tenacity.py
```

`probar_red.py` termina con un 404 a propósito: ese fallo no se repite. `avisar_encargada.py` se ejecuta con la tienda cerrada, para ver qué hace el programa cuando nadie contesta.
