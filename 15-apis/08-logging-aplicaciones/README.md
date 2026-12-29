# Registrar lo que ocurre

`consultar.py` pregunta por tres pedidos, enseña los avisos en pantalla y guarda el detalle en `buzon.jsonl`. Abre primero la tienda en otra terminal:

```bash
uv run python 15-apis/08-logging-aplicaciones/tienda_local.py
```

```bash
uv run python 15-apis/08-logging-aplicaciones/consultar.py
uv run python 15-apis/08-logging-aplicaciones/cortadas.py
```

`cortadas.py` no necesita la tienda: busca en `datos/registro_2025.jsonl` las respuestas que se quedaron a medias.
