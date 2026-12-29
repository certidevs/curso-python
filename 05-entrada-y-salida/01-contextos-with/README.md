# Gestores de contexto y with

`contextos.ipynb`: comprueba el cierre automático con `with`, compara con `finally`, abre dos ficheros a la vez, usa `suppress()` y gestiona transacciones de `sqlite3` con `closing()`.

```bash
uv run jupyter nbconvert --to notebook --execute --stdout 05-entrada-y-salida/01-contextos-with/contextos.ipynb > /dev/null
```

Al ejecutarlo crea `notas.txt` y `copia.txt` en esta carpeta (no se suben al repositorio).
