# Python-dotenv y variables de entorno

Carga variables de configuración desde un fichero `.env` sin escribir claves en el código. Copia `.env.example` a `.env` antes de probar `ver_config.py` y `validar.py`.

```bash
cp 07-entornos-y-dependencias/06-dotenv/.env.example 07-entornos-y-dependencias/06-dotenv/.env
uv run python 07-entornos-y-dependencias/06-dotenv/ver_config.py
LOG_LEVEL=DEBUG uv run python 07-entornos-y-dependencias/06-dotenv/ver_config.py
uv run python 07-entornos-y-dependencias/06-dotenv/dotenv_valores.py
uv run python -m dotenv -f 07-entornos-y-dependencias/06-dotenv/.env run -- python 07-entornos-y-dependencias/06-dotenv/validar.py
```

Sin las variables cargadas, `validar.py` sale a propósito con código 1. Las reglas que conviene tener en `.gitignore` son `.env`, `.env.local`, `.env.*.local` y `.venv/`.
