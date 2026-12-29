# Módulo 5. Entrada y salida

Código ejecutable de las lecciones sobre gestores de contexto, lectura y escritura de archivos, flujos estándar, temporales y archivos comprimidos, con dos prácticas con solución.

| Lección | Carpeta |
|---|---|
| Gestores de contexto y with | [`01-contextos-with`](01-contextos-with/) |
| Entrada, salida y manejo de archivos | [`02-archivos-entrada-y-salida`](02-archivos-entrada-y-salida/) |
| Entrada y salida avanzada | [`03-stdin-stdout-stderr`](03-stdin-stdout-stderr/) |
| Archivos temporales | [`04-tempfile`](04-tempfile/) |
| Archivos comprimidos | [`05-zipfile-tarfile-gzip`](05-zipfile-tarfile-gzip/) |

Antes de ejecutar el código, descarga los datos desde la raíz del repositorio:

```bash
uv run python datos/descargar.py
```

Los cuadernos buscan los datos en `../../datos`. Los scripts `.py` se ejecutan desde la raíz del repositorio y usan rutas que empiezan por `datos/`.

Extras de este módulo:

- [`chuleta.md`](chuleta.md): resumen rápido en tabla de entrada, salida y compresión.
- [`practicas/`](practicas/): dos prácticas nuevas con comprobaciones y sus soluciones en `practicas/soluciones/`.
