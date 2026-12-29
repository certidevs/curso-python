# Módulo 7. Entornos y dependencias

Crea proyectos con `uv` y `pyproject.toml`, entiende qué hacen `venv` y `pip` por debajo, saca la configuración a `.env` y revisa el código con Ruff.

| Lección | Carpeta | Qué hace |
|---|---|---|
| uv, el gestor de paquetes moderno de Python | [`01-uv`](01-uv/) | Crea un proyecto con `uv init`, añade bibliotecas y reprodúcelo con `uv sync --locked` |
| pyproject.toml, el manifiesto moderno de proyectos Python | [`02-pyproject-toml`](02-pyproject-toml/) | Lee un manifiesto `pyproject.toml` tabla por tabla y empaqueta con `uv build` |
| Entornos virtuales con venv | [`03-virtualenv-venv-entornos`](03-virtualenv-venv-entornos/) | Órdenes para crear, activar y comprobar un entorno aislado con `venv` |
| Dependencias con pip y requirements.txt | [`04-pip-requirements-parte-1`](04-pip-requirements-parte-1/) | Instala un `requirements.txt`, compruébalo con `pip check` y congela las versiones |
| Gestión de dependencias (pip, requirements.txt) - parte 2 | [`05-pip-requirements-parte-2`](05-pip-requirements-parte-2/) | Diagnostica conflictos de versiones, actualiza sin saltos y limpia la caché |
| Python-dotenv y variables de entorno | [`06-dotenv`](06-dotenv/) | Saca claves y rutas de conexión a `.env` y las carga con `load_dotenv()` |
| Ruff, análisis estático y formato de Python | [`07-ruff`](07-ruff/) | Revisa avisos con `ruff check`, corrige con criterio y ordena espacios con `ruff format` |

Además de las lecciones, esta carpeta tiene dos extras:

- [`chuleta.md`](chuleta.md): `uv`, `pyproject.toml`, `venv`, `pip`, `python-dotenv` y Ruff, en tabla.
- [`practicas/`](practicas/): dos prácticas nuevas con sus comprobaciones y su solución en `practicas/soluciones/`.
