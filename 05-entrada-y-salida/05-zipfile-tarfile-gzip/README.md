# Archivos comprimidos

Scripts que inspeccionan y extraen `datos/brujula.zip` de forma segura, prueban `filter="data"` en `tarfile` y comprimen con `gzip`.

```bash
uv run python 05-entrada-y-salida/05-zipfile-tarfile-gzip/mirar.py
uv run python 05-entrada-y-salida/05-zipfile-tarfile-gzip/raro.py
uv run python 05-entrada-y-salida/05-zipfile-tarfile-gzip/revisar.py
uv run python 05-entrada-y-salida/05-zipfile-tarfile-gzip/leer_sin_extraer.py
uv run python 05-entrada-y-salida/05-zipfile-tarfile-gzip/pisar.py
uv run python 05-entrada-y-salida/05-zipfile-tarfile-gzip/extraer.py
uv run python 05-entrada-y-salida/05-zipfile-tarfile-gzip/rechazar.py
uv run python 05-entrada-y-salida/05-zipfile-tarfile-gzip/comprimir_gzip.py
uv run python 05-entrada-y-salida/05-zipfile-tarfile-gzip/contrasena.py
```

Ejecuta `raro.py` antes que `revisar.py`. Si repites `extraer.py`, borra antes la carpeta `entrada/`. Los ficheros y carpetas que generan no se suben al repositorio.
