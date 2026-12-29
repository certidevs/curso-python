# Chuleta de entornos, dependencias y Ruff

## uv y pyproject.toml

| Orden | Qué hace |
|---|---|
| `uv init proyecto` | Crea el proyecto con `pyproject.toml` y `src/` |
| `uv add biblioteca` | Añade la dependencia y actualiza `uv.lock` y `.venv` |
| `uv add --dev herramienta` | La añade al grupo `dev` de `[dependency-groups]` |
| `uv add --optional extra bib` | La añade a `[project.optional-dependencies]` |
| `uv remove biblioteca` | La quita del manifiesto, el bloqueo y el entorno |
| `uv run programa` | Ejecuta dentro del entorno sin activarlo |
| `uv sync --locked` | Reconstruye el entorno exacto de `uv.lock` |
| `uv lock` | Recalcula `uv.lock` tras editar `pyproject.toml` |
| `uv build` | Genera `.tar.gz` y `.whl` en `dist/` |

| Tabla de `pyproject.toml` | Qué declara |
|---|---|
| `[project]` | Ficha del programa y `dependencies` |
| `[project.optional-dependencies]` | Extras que pide quien instala |
| `[dependency-groups]` | Herramientas solo para desarrollo |
| `[project.scripts]` | Órdenes de terminal del paquete |
| `[build-system]` | Herramienta que construye el paquete |
| `[tool.*]` | Ajustes de Ruff, pytest y otras utilidades |

## venv y pip

| Tarea | Orden (macOS y Linux) | Orden (Windows PowerShell) |
|---|---|---|
| Crear entorno | `uv run python -m venv .venv` | `uv run python -m venv .venv` |
| Activar entorno | `source .venv/bin/activate` | `.\.venv\Scripts\Activate.ps1` |
| Comprobar aislamiento | `python -c "import sys; print(sys.prefix != sys.base_prefix)"` | Igual |
| Ejecutar sin activar | `./.venv/bin/python programa.py` | `.\.venv\Scripts\python.exe programa.py` |
| Instalar desde fichero | `python -m pip install -r requirements.txt` | Igual |
| Verificar compatibilidad | `python -m pip check` | Igual |
| Guardar foto exacta | `python -m pip freeze > requirements-lock.txt` | Igual |
| Ver paquetes atrasados | `python -m pip list --outdated --format=json` | Igual |
| Limpiar caché | `python -m pip cache purge` | Igual |

## Variables de entorno con python-dotenv

| Situación | Qué escribes |
|---|---|
| Leer una variable opcional | `os.environ.get("APP_MODO", "desarrollo")` |
| Cargar `.env` (manda el sistema) | `load_dotenv(encoding="utf-8")` |
| Forzar que `.env` sobrescriba | `load_dotenv(override=True, encoding="utf-8")` |
| Leer `.env` sin tocar `os.environ` | `dotenv_values(".env", encoding="utf-8")` |
| Ejecutar cargando `.env` | `uv run python -m dotenv run -- python validar.py` |
| Convertir un texto booleano | `os.environ.get("DEBUG", "False").lower() == "true"` |

Sube `.env.example` al repositorio y añade `.env`, `.env.local`, `.env.*.local` y `.venv/` a `.gitignore`.

## Ruff

| Orden | Qué hace |
|---|---|
| `ruff check .` | Busca errores y problemas de estilo |
| `ruff check --fix --diff .` | Enseña las correcciones seguras sin aplicarlas |
| `ruff check --fix --unsafe-fixes --diff .` | Enseña también correcciones inseguras |
| `ruff rule F401` | Explica una regla con ejemplos |
| `ruff format --diff .` | Muestra cambios de formato |
| `ruff format --check .` | Comprueba el formato sin tocar ficheros |

En `[tool.ruff.lint]`, `select` sustituye las reglas por defecto; `extend-select` las amplía.
