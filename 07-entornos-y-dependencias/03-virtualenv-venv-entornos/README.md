# Entornos virtuales con venv

Esta lección solo usa órdenes de terminal para crear y comprobar un entorno virtual aislado en `laboratorio/.venv`.

En macOS y Linux:

```bash
uv run python -m venv laboratorio/.venv
source laboratorio/.venv/bin/activate
python -m pip install requests
python -c "import requests; print(requests.__name__)"
python -c "import sys; print(sys.prefix != sys.base_prefix)"
python -m pip list
deactivate
```

En Windows (PowerShell):

```powershell
uv run python -m venv laboratorio\.venv
.\laboratorio\.venv\Scripts\Activate.ps1
python -m pip install requests
python -c "import sys; print(sys.prefix != sys.base_prefix)"
deactivate
```

Para ejecutar sin activar el entorno, llama al intérprete por su ruta (`./laboratorio/.venv/bin/python` o `.\laboratorio\.venv\Scripts\python.exe`). Si se estropea, borra la carpeta y vuelve a crearla.
