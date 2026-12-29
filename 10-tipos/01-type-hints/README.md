# Type hints en Python

Anotaciones de tipo sobre pedidos y mensajes de Brújula. `hora.py` y `reparto.py` enseñan qué ignora Python y qué detecta `ty`.

Desde la raíz del repositorio:

```bash
uv run python 10-tipos/01-type-hints/estados.py
uv run python 10-tipos/01-type-hints/anotaciones.py
uv run ty check 10-tipos/01-type-hints/estados.py 10-tipos/01-type-hints/anotaciones.py
```

Al pasar `ty check` sobre `hora.py` y `reparto.py` verás a propósito un aviso en cada uno.
