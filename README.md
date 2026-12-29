# Código y prácticas del curso completo de Python

El código, los datos y las prácticas del [curso completo de Python](https://campus.certidevs.com/catalogo/cursos/certificado-completo-python) de CertiDevs. Cada lección tiene su carpeta con los scripts y los cuadernos que se ejecutan en ella. Además, cada módulo trae dos prácticas nuevas con su solución y una chuleta de una página.

Las explicaciones, las capturas, los vídeos y los retos con corrección están en el curso.

## Empieza aquí

Necesitas [uv](https://docs.astral.sh/uv/getting-started/installation/), que instala Python por ti, y [Visual Studio Code](https://code.visualstudio.com/) con las extensiones de Python y Jupyter.

1. Descarga el repositorio: botón **Code** y, después, **Download ZIP**. Si ya usas Git:

   ```bash
   git clone https://github.com/certidevs/curso-python.git
   ```

2. Abre una terminal en la carpeta y prepara el entorno y los datos:

   ```bash
   uv sync
   uv run python datos/descargar.py
   ```

3. Abre la carpeta en Visual Studio Code. En los cuadernos, pulsa *Select Kernel* y elige el entorno `.venv` del proyecto.

## Qué hay dentro

Son 67 lecciones en once módulos, numerados como en el curso.

| Módulo | Lecciones | Qué cubre | Para practicar | Para consultar |
|---|---|---|---|---|
| [1. Introducción](01-introduccion/) | 5 | El trabajo del analista, la instalación, los cuadernos y el primer análisis, del CSV a la respuesta | [Dos prácticas](01-introduccion/practicas/) | [Chuleta](01-introduccion/chuleta.md) |
| [2. Sintaxis](02-sintaxis/) | 8 | Tipos, variables, operadores, condiciones, bucles, funciones y excepciones | [Dos prácticas](02-sintaxis/practicas/) | [Chuleta](02-sintaxis/chuleta.md) |
| [3. Estructuras de datos](03-estructuras-de-datos/) | 5 | Listas, diccionarios, tuplas, conjuntos y comprensiones | [Dos prácticas](03-estructuras-de-datos/practicas/) | [Chuleta](03-estructuras-de-datos/chuleta.md) |
| [4. Biblioteca estándar](04-biblioteca-estandar/) | 14 | Rutas, CSV, JSON, fechas, `collections`, `math`, `random`, `statistics`, `re`, `pickle`, `sys` y `os` | [Dos prácticas](04-biblioteca-estandar/practicas/) | [Chuleta](04-biblioteca-estandar/chuleta.md) |
| [5. Entrada y salida](05-entrada-y-salida/) | 5 | `with`, ficheros, tuberías, temporales y archivos comprimidos | [Dos prácticas](05-entrada-y-salida/practicas/) | [Chuleta](05-entrada-y-salida/chuleta.md) |
| [6. Módulos y paquetes](06-modulos-y-paquetes/) | 4 | Repartir el código en ficheros, programas de terminal con `argparse` y depuración | [Dos prácticas](06-modulos-y-paquetes/practicas/) | [Chuleta](06-modulos-y-paquetes/chuleta.md) |
| [7. Entornos y dependencias](07-entornos-y-dependencias/) | 7 | `uv`, `pyproject.toml`, `venv`, `pip`, `.env` y Ruff | [Dos prácticas](07-entornos-y-dependencias/practicas/) | [Chuleta](07-entornos-y-dependencias/chuleta.md) |
| [10. Tipos](10-tipos/) | 4 | *Type hints*, `Protocol`, Pydantic y esquemas JSON | [Dos prácticas](10-tipos/practicas/) | [Chuleta](10-tipos/chuleta.md) |
| [11. Bases de datos](11-bases-de-datos/) | 5 | SQLite, MySQL y MongoDB desde Python | [Dos prácticas](11-bases-de-datos/practicas/) | [Chuleta](11-bases-de-datos/chuleta.md) |
| [13. Web scraping](13-web-scraping/) | 7 | Beautiful Soup, selectores, paginación, sesiones, Selenium y limpieza con pandas | [Dos prácticas](13-web-scraping/practicas/) | [Chuleta](13-web-scraping/chuleta.md) |
| [16. Informe reproducible](16-informe-reproducible/) | 3 | NumPy y pandas, Git en VS Code y cómo comprobar el código que escribe una IA | [Dos prácticas](16-informe-reproducible/practicas/) | [Chuleta](16-informe-reproducible/chuleta.md) |

Los módulos 8, 9, 12, 14, 15 y 17 (objetos, programación funcional, testing, Python moderno, APIs y herramientas profesionales) y la lección de dataclasses se añaden aquí cuando se publica su versión renovada en el curso.

Tres módulos traen también código para reutilizar en tus proyectos: [un almacén SQLite](11-bases-de-datos/plantillas/), [un cliente para leer páginas web](13-web-scraping/plantillas/) y [un informe semanal](16-informe-reproducible/plantillas/).

## Cómo se ejecuta

Los cuadernos (`.ipynb`) se abren en Visual Studio Code y se ejecutan de arriba abajo. Los scripts (`.py`) se ejecutan siempre desde la carpeta del repositorio, porque leen los ficheros de `datos/`:

```bash
uv run python 02-sintaxis/01-tipos-de-datos/tipos_de_datos.py
```

El `README.md` de cada lección trae la orden exacta. Conviene saber esto antes de empezar:

- **Los errores a propósito.** Varias lecciones enseñan a leer un mensaje de error. Aquí el programa captura el error, escribe su tipo y su motivo, y sigue hasta el final.
- **Los ficheros que se generan.** Algunos ejemplos guardan una gráfica, un CSV o un ZIP. Se quedan en tu ordenador: `.gitignore` los deja fuera del repositorio.
- **Las bases de datos.** SQLite funciona sin instalar nada. Para MySQL y MongoDB, el `README.md` de cada lección trae la orden de Docker que arranca un servidor de prueba.
- **Las webs de internet.** Las tres últimas lecciones de web scraping visitan páginas de prueba públicas, que pueden cambiar o no responder, y una de ellas abre Google Chrome. El resto funciona sin conexión una vez bajados los datos. Ningún ejemplo necesita claves ni gasta dinero.
- **Windows.** Las órdenes valen también en PowerShell, con un cambio: donde veas `/dev/null`, escribe `$null`.

## Las prácticas

Cada `practica_1.py` y `practica_2.py` trae el enunciado al principio, un hueco para tu código y unas comprobaciones al final. Al ejecutarla falla hasta que la resuelves. Si te atascas, la solución está en `practicas/soluciones/`.

## Comprueba que todo funciona

```bash
uv run python comprobar.py          # todos los módulos
uv run python comprobar.py 02 05    # solo esos dos
```

Ejecuta los scripts, los cuadernos y las soluciones, y te dice cuáles fallan. Es la misma comprobación que se ejecuta en GitHub con cada cambio, donde también se prueban MySQL y MongoDB.

## Los datos: Brújula

Brújula es una tienda de material de montaña inventada. Sus datos van de enero de 2024 a diciembre de 2025 y se descargan en `datos/`. El fichero `datos/LEEME.txt` los describe.

| Fichero | Qué es |
|---|---|
| `ventas_semana.csv` | Una semana de ventas, una fila por producto vendido |
| `ventas.csv` | Dos años de ventas, una fila por producto vendido |
| `pedidos.csv` | Un pedido por fila: cliente, fecha, canal y estado |
| `lineas_pedido.csv` | Los productos de cada pedido |
| `productos.csv` | Catálogo: categoría, precio y coste |
| `clientes.csv` | Clientes: ciudad, fecha de alta y captación |
| `opiniones.csv` | Puntuación de 1 a 5 de algunos pedidos |
| `exportacion_pedidos.csv` | Una exportación sin limpiar, con sus errores |
| `mensajes.csv` | Mensajes que recibe atención al cliente |
| `formulario.jsonl` | Respuestas del formulario de contacto, una por línea |

## Licencia

[MIT](LICENSE), con CertiDevs como titular. Puedes usar el código, cambiarlo y compartirlo.
