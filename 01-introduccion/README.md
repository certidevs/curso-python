# Módulo 1. Introducción

La primera presentación de Python, el trabajo del analista, la instalación del
entorno, los cuadernos de Jupyter y el primer análisis completo: del CSV a la
respuesta.

| Lección | Carpeta |
|---|---|
| Introducción a Python | [`01-introduccion`](01-introduccion/) |
| El trabajo de un analista de datos | [`02-el-trabajo-del-analista`](02-el-trabajo-del-analista/) |
| Instalar Python, uv y Visual Studio Code | [`03-instalar-herramientas`](03-instalar-herramientas/) |
| Cuadernos de Jupyter paso a paso | [`04-cuadernos-jupyter`](04-cuadernos-jupyter/) |
| Del CSV a la respuesta | [`05-del-csv-a-la-respuesta`](05-del-csv-a-la-respuesta/) |

Antes de ejecutar nada, desde la carpeta del repositorio:

```bash
uv sync
uv run python datos/descargar.py
```

Los cuadernos se leen y se ejecutan de arriba abajo. Los scripts se ejecutan
desde la raíz del repositorio, porque leen los datos de `datos/`. La
explicación de cada paso está en la lección del curso.

Además de las lecciones, esta carpeta tiene dos extras:

- [`chuleta.md`](chuleta.md): pandas y cuadernos del módulo, en tabla.
- [`practicas/`](practicas/): dos análisis nuevos para rellenar, con su
  solución en `practicas/soluciones/`.
