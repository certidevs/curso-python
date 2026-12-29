# Chuleta del módulo 17

## Editor y proyecto

| Orden o fichero | Para qué sirve |
|---|---|
| `.vscode/extensions.json` | Recomienda las extensiones del equipo |
| `.vscode/settings.json` | Comparte formato y organización de imports |
| `pyproject.toml` | Declara dependencias, herramientas y configuración |
| `uv sync --locked` | Instala exactamente lo fijado en `uv.lock` |
| `uvx ruff check ventas.py` | Ejecuta Ruff sin añadirlo al proyecto |
| `uv add --script informe.py pandas` | Declara las dependencias de un script |
| `uv python pin <version>` | Fija el intérprete del proyecto |

## Tipos y estilo

| Orden o comentario | Para qué sirve |
|---|---|
| `uv run ruff check` | Encuentra imports sin usar y otros errores |
| `uv run ruff format --check` | Comprueba el formato sin modificar ficheros |
| `uv run ty check --output-format concise` | Revisa tipos y resume cada diagnóstico |
| `# ty: ignore[invalid-assignment]` | Ignora solo una regla justificada en una línea |
| `[tool.ty.rules]` | Configura el nivel de una regla |
| `ty-baseline.json` | Guarda los diagnósticos existentes como línea base |

## Commits e integración continua

| Orden o fichero | Para qué sirve |
|---|---|
| `.pre-commit-config.yaml` | Declara los hooks locales |
| `uvx prek install` | Instala el hook en tu repositorio |
| `uvx prek run --all-files` | Ejecuta los hooks sobre todos los ficheros |
| `.github/workflows/comprobar.yml` | Ejecuta las comprobaciones en GitHub Actions |
| `uv run pytest` | Ejecuta las pruebas del proyecto |
| Clon limpio | Reproduce fallos por ficheros que no están en Git |
