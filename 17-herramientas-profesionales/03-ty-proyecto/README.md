# Comprobar los tipos de un proyecto con ty

Un proyecto pequeño con dos errores de tipos en `src/informe_tienda/informe.py`. Las pruebas pasan, y ty los encuentra sin ejecutar nada:

```bash
cd 17-herramientas-profesionales/03-ty-proyecto
uv sync --locked
uv run pytest
uv run ty check --output-format concise
```

`uv run ty check --baseline ty-baseline.json` compara con los errores ya conocidos y solo falla con los nuevos. En `diagnosticos/` están el fichero corregido y el que ignora una sola regla.
