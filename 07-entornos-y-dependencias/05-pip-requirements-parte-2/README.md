# Gestión de dependencias (pip, requirements.txt) - parte 2

Reproduce y diagnostica un conflicto de versiones con `conflicto.txt`, actualiza respetando `requirements.txt` y limpia restos o caché.

```bash
uv run python -m venv entorno/.venv
source entorno/.venv/bin/activate
python -m pip install -r 07-entornos-y-dependencias/05-pip-requirements-parte-2/conflicto.txt
python -m pip install -r 07-entornos-y-dependencias/05-pip-requirements-parte-2/requirements.txt
python -m pip list --outdated --format=json
python -m pip install --upgrade -r 07-entornos-y-dependencias/05-pip-requirements-parte-2/requirements.txt
python -m pip check
```

`conflicto.txt` falla a propósito con `ResolutionImpossible` porque las dos líneas piden versiones incompatibles.
