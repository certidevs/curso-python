# uv, el gestor de paquetes moderno de Python

Esta lección usa órdenes de `uv` para crear un proyecto, añadir bibliotecas, ejecutar sin activar el entorno y reproducirlo con `uv.lock`.

```bash
uv init --quiet demo
cd demo
uv add --quiet requests
uv tree
uv run demo
```

Para reproducir el proyecto en otra carpeta, copia `pyproject.toml`, `uv.lock`, `.python-version`, `README.md` y `src/`, y ejecuta:

```bash
uv sync --locked
uv run demo
```

Si editas `pyproject.toml` a mano y `uv sync --locked` rechaza el bloqueo, recalcúlalo con `uv lock`. Para migrar un `requirements.txt`:

```bash
uv add --quiet --no-sync -r requirements.txt
uv export --quiet --format requirements.txt --no-hashes > requirements-export.txt
```
