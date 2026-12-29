# Dónde encaja un modelo

`medir.py` compara lo que dice el clasificador de reglas con la categoría correcta de cada mensaje, y `nuevos.py` lo prueba con mensajes que no conoce. Las pruebas valen para cualquier clasificador que cumpla el mismo contrato, también uno que use un modelo de IA.

```bash
uv run python 15-apis/10-modelo-ia-integracion/medir.py
uv run python 15-apis/10-modelo-ia-integracion/nuevos.py
uv run pytest 15-apis/10-modelo-ia-integracion
```

Ningún ejemplo llama a un modelo ni gasta dinero.
