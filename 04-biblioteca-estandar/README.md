# Módulo 4. Biblioteca estándar

Código ejecutable de las lecciones de la biblioteca estándar de Python, con los
datos de Brújula y dos prácticas con solución.

| Lección | Carpeta |
|---|---|
| Rutas de ficheros con pathlib | [`01-pathlib`](01-pathlib/) |
| Leer y escribir CSV | [`02-csv`](02-csv/) |
| JSON: datos dentro de datos | [`03-json`](03-json/) |
| Fechas y horas con datetime | [`04-datetime`](04-datetime/) |
| Módulo time | [`05-time`](05-time/) |
| Módulo collections | [`06-collections`](06-collections/) |
| Módulo math | [`07-math`](07-math/) |
| Módulo random | [`08-random`](08-random/) |
| Módulo statistics - parte 1 | [`09-statistics-parte-1`](09-statistics-parte-1/) |
| Módulo statistics - parte 2 | [`10-statistics-parte-2`](10-statistics-parte-2/) |
| Módulo re | [`11-expresiones-regulares-re`](11-expresiones-regulares-re/) |
| Módulo pickle | [`12-pickle`](12-pickle/) |
| Módulo sys | [`13-modulo-sys`](13-modulo-sys/) |
| Módulo os | [`14-os`](14-os/) |

Antes de ejecutar los cuadernos y scripts, descarga los datos desde la raíz del
repositorio:

```bash
uv run python datos/descargar.py
```

Los cuadernos buscan los datos en `../../datos`. Los scripts de `13-modulo-sys`
se ejecutan desde la raíz del repositorio y reciben rutas que empiezan por
`datos/`.

Extras de este módulo:

- [`chuleta.md`](chuleta.md): resumen rápido en tabla de los módulos vistos.
- [`practicas/`](practicas/): dos prácticas nuevas con comprobaciones y sus
  soluciones en `practicas/soluciones/`.
