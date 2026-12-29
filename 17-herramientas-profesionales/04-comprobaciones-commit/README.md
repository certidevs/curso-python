# Comprobaciones antes de cada commit

`.pre-commit-config.yaml` pasa Ruff y ty antes de cada commit. Para probarlo hace falta un repositorio propio: copia esta carpeta fuera de aquí, abre una terminal dentro de la copia y ejecuta:

```bash
git init -b main
uv sync --locked
uvx prek install
git add .
git commit -m "Primera versión"
```

El commit se detiene a propósito: Ruff corrige `pedido.py` y ty encuentra un error en `borrador.py`. Corrige el tipo o borra ese fichero, repite `git add .` y vuelve a confirmar. En `diagnosticos/` está cada versión de la lección, y las comprobaciones no la tocan.

Las pruebas del proyecto se ejecutan con `uv run pytest`.
