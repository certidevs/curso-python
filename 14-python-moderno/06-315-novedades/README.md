# Novedades de Python 3.15

`novedades_315.ipynb` reúne las celdas de la lección: `lazy import`, `frozendict`, `sentinel`, el asterisco para juntar listas y `strptime` sin año. El entorno del repositorio ya usa la 3.15.

```bash
uv run jupyter nbconvert --to notebook --execute --stdout 14-python-moderno/06-315-novedades/novedades_315.ipynb > /dev/null
uv run python 14-python-moderno/06-315-novedades/pendiente.py
```

| Programa | Qué enseña |
|---|---|
| `informe.py` | Sin argumentos, contesta cómo se usa y termina con código 1 |
| `pendiente.py` | `lazy import`; con `--no-project --python 3.14` da `SyntaxError` |
| `tarifas.py` | El programa de partida del ejercicio: la fecha sin año da `ValueError` |
| `tarifas_corregida.py` | La solución: la última línea se para con `TypeError`, porque nadie puede cambiar las tarifas |
