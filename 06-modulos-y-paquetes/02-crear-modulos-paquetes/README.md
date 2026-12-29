# Crear módulos y paquetes

Divide la lectura y las reglas del buzón de Brújula en el paquete `buzon/` y enseña el resultado con Rich.

Desde la raíz del repositorio:

```bash
uv run python 06-modulos-y-paquetes/02-crear-modulos-paquetes/saludo.py
uv run python 06-modulos-y-paquetes/02-crear-modulos-paquetes/turno.py
uv run python 06-modulos-y-paquetes/02-crear-modulos-paquetes/resumen.py
PYTHONPATH=06-modulos-y-paquetes/02-crear-modulos-paquetes uv run python -m buzon
```

`saludo.py` muestra a propósito el problema de importar `formulario.py` sin `if __name__ == "__main__"`.
