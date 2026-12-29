# Módulo 17. Herramientas de un proyecto profesional

Prepara el editor, elige la versión de Python de cada proyecto, comprueba los tipos y haz que Git y GitHub revisen tu código en cada cambio.

| Lección | Carpeta | Qué hace |
|---|---|---|
| VS Code para Python: extensiones y ajustes | [`01-vscode-extensiones`](01-vscode-extensiones/) | Recomienda extensiones y formatea al guardar desde `.vscode/` |
| uv: herramientas, versiones de Python y scripts | [`02-uv-herramientas-versiones`](02-uv-herramientas-versiones/) | Ejecuta herramientas sin instalarlas y scripts que declaran sus dependencias |
| Comprobar los tipos de un proyecto con ty | [`03-ty-proyecto`](03-ty-proyecto/) | Encuentra dos errores de tipos y guarda una línea base |
| Comprobaciones antes de cada commit | [`04-comprobaciones-commit`](04-comprobaciones-commit/) | Detiene el commit si Ruff o ty encuentran un fallo |
| Integración continua con GitHub Actions | [`05-integracion-continua`](05-integracion-continua/) | Ejecuta las mismas comprobaciones en GitHub con cada `push` |

Cada carpeta es un proyecto con su propio `pyproject.toml` y su `uv.lock`. Los errores que enseña cada lección están puestos a propósito y las versiones corregidas, en su carpeta `diagnosticos/`.

Además de las lecciones, esta carpeta tiene dos extras:

- [`chuleta.md`](chuleta.md): VS Code, uv, ty, los hooks de Git y GitHub Actions, en tabla.
- [`practicas/`](practicas/): dos prácticas nuevas con sus comprobaciones y su solución en `practicas/soluciones/`.
