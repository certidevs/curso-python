# Integración continua con GitHub Actions

`.github/workflows/comprobar.yml` ejecuta Ruff, ty y pytest con dos versiones de Python. GitHub solo lee los flujos que están en la raíz de un repositorio: copia esta carpeta a uno tuyo para verlo funcionar.

```bash
cd 17-herramientas-profesionales/05-integracion-continua
uv sync --locked
uv run pytest
```

Una de las dos pruebas falla a propósito: espera 18,90 € por cero unidades. Es el fallo que se busca en el registro de GitHub Actions, y la prueba corregida está en `diagnosticos/test_pedido_corregido.py`.
