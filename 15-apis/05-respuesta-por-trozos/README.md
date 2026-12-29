# Leer una respuesta según llega

`chat.py` enseña la misma respuesta entera y por trozos. Abre primero la tienda en otra terminal:

```bash
uv run python 15-apis/05-respuesta-por-trozos/tienda_local.py
```

```bash
uv run python 15-apis/05-respuesta-por-trozos/chat.py
uv run python 15-apis/05-respuesta-por-trozos/leer_registro.py
```

Los demás programas funcionan sin la tienda: `cuenta.py` y `sin_negritas.py` explican `yield`, `leer_registro.py` mide la memoria al leer `datos/registro_2025.jsonl` y `dos_veces.py` recorre dos veces el mismo generador.
