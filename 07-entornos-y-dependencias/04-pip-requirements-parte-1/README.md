# Dependencias con pip y requirements.txt

Instala `requirements.txt` en un entorno limpio, revisa compatibilidad con `pip check` y guarda la foto exacta en `requirements-lock.txt`.

```bash
uv run python -m venv entorno/.venv
source entorno/.venv/bin/activate
python -m pip install -r 07-entornos-y-dependencias/04-pip-requirements-parte-1/requirements.txt
python -m pip check
python -m pip freeze > requirements-lock.txt
```

En PowerShell, activa el entorno con `.\entorno\.venv\Scripts\Activate.ps1`.
