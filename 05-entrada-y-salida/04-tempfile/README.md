# Archivos temporales

Scripts que crean ficheros y carpetas temporales con `tempfile` y guardan un informe sin dejarlo a medias con `delete_on_close=False` y `replace()`.

```bash
uv run python 05-entrada-y-salida/04-tempfile/temporal.py
uv run python 05-entrada-y-salida/04-tempfile/con_nombre.py
uv run python 05-entrada-y-salida/04-tempfile/en_memoria.py
uv run python 05-entrada-y-salida/04-tempfile/carpeta_temporal.py
uv run python 05-entrada-y-salida/04-tempfile/mkdtemp_ejemplo.py
uv run python 05-entrada-y-salida/04-tempfile/a_medias.py
uv run python 05-entrada-y-salida/04-tempfile/seguro.py
uv run python 05-entrada-y-salida/04-tempfile/borrado.py
```

`a_medias.py` y `seguro.py` crean `informe.txt` en la carpeta desde la que los ejecutas (no se sube al repositorio).
