# Prácticas del módulo 7

Dos prácticas para fijar variables de entorno con `python-dotenv`, manifiestos `pyproject.toml`, entornos `venv` y comprobación real con Ruff.

| Práctica | Qué resuelve |
|---|---|
| `practica_1.py` | Leer un `.env` real respetando las variables del entorno, convertir tipos y detectar faltas sin filtrar valores |
| `practica_2.py` | Escribir un `pyproject.toml` válido, corregir un fichero para que pase `ruff check` y `ruff format --check`, y aislar un entorno `venv` |

Ejecuta cada práctica desde la raíz del repositorio:

```bash
uv run python 07-entornos-y-dependencias/practicas/practica_1.py
uv run python 07-entornos-y-dependencias/practicas/practica_2.py
```

Las soluciones están en `soluciones/`.
