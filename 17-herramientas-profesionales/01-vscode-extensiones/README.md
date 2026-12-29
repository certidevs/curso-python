# VS Code para Python: extensiones y ajustes

Abre esta carpeta en VS Code, no la del repositorio, para que use su `.vscode/`: `extensions.json` recomienda las extensiones y `settings.json` formatea al guardar.

`ventas.py` tiene un `import` sin usar, un tipo incorrecto y espacios de más. Con Ruff y ty activos, el editor señala los dos primeros y corrige los espacios al guardar. El resultado está en `diagnosticos/ventas_corregido.py`.

```bash
uv run python 17-herramientas-profesionales/01-vscode-extensiones/ventas.py
```
