# Chuleta de entrada y salida

Resumen rápido de contextos, ficheros, flujos estándar, temporales y archivos comprimidos en una página.

## Modos de `open()` y bloques `with`

| Operación | Qué hace |
|---|---|
| `open(ruta, "r", encoding="utf-8")` | Lee texto; falla si no existe |
| `open(ruta, "w", encoding="utf-8")` | Escribe texto; vacía el fichero al abrirlo |
| `open(ruta, "a", encoding="utf-8")` | Añade texto al final sin borrar lo anterior |
| `open(ruta, "x", encoding="utf-8")` | Crea y escribe; falla si ya existe |
| `open(ruta, "rb")` / `"wb"` | Lee o escribe bytes (sin `encoding`) |
| `with open(a) as f1, open(b) as f2:` | Abre varios ficheros y los cierra en orden inverso |
| `with suppress(FileNotFoundError):` | Ignora solo el error previsto dentro del bloque |
| `with closing(sqlite3.connect(...)) as c:` | Cierra la conexión al salir (`with c:` solo confirma o deshace) |

Prepara siempre el texto antes de abrir en modo `"w"`. Si algo falla tras abrirlo, el contenido anterior ya se ha perdido.

## Flujos estándar y terminal

| Canal o herramienta | Uso |
|---|---|
| `sys.stdin` | Entrada estándar (teclado o tubería `\|`) |
| `sys.stdout` | Salida normal de datos (`>` en la terminal) |
| `sys.stderr` | Avisos y errores (`print(..., file=sys.stderr)`, `2>`) |
| `sys.stdout.isatty()` | `True` si escribe en terminal interactiva, `False` si está redirigida |
| `contextlib.redirect_stdout(io.StringIO())` | Captura en memoria lo que imprime un bloque |
| `json.load(sys.stdin)` / `json.dump(obj, sys.stdout)` | Encadena programas que intercambian JSON |

## Ficheros y carpetas temporales

| Función de `tempfile` | Qué crea y cómo se limpia |
|---|---|
| `TemporaryFile()` | Fichero anónimo (binario por defecto); se borra al salir |
| `NamedTemporaryFile(delete=True)` | Fichero con nombre único en `.name`; se borra al salir |
| `NamedTemporaryFile(..., dir=p, delete_on_close=False)` | Permite cerrarlo y renombrarlo con `Path.replace()` |
| `SpooledTemporaryFile(max_size=1024)` | Vive en memoria hasta superar el límite y luego pasa a disco |
| `TemporaryDirectory()` | Carpeta temporal que se borra entera al salir del `with` |
| `mkdtemp(prefix="...")` | Carpeta temporal que debes borrar tú con `shutil.rmtree()` |

Para guardar un informe sin dejarlo a medias: escribe en un `NamedTemporaryFile` de la misma carpeta con `delete_on_close=False`, ciérralo con `close()` y reemplaza el destino con `Path(temporal.name).replace(ruta)`.

## Archivos comprimidos

| Módulo | Operación segura |
|---|---|
| `zipfile` | `ZipFile(ruta).infolist()` para ver nombres y tamaños antes de extraer |
| `zipfile` | `PurePosixPath(m.filename)`: rechaza rutas absolutas o con `..` |
| `zipfile` | `zipfile.Path(archivo, "interno/datos.csv")` para leer sin extraer |
| `zipfile` | `Path("destino").mkdir()` sin `exist_ok=True` antes de `extractall("destino")` |
| `zipfile` | `compression=zipfile.ZIP_DEFLATED` al crear un ZIP (`setpassword()` no cifra) |
| `tarfile` | `archivo.extractall("destino", filter="data")` para bloquear rutas peligrosas |
| `gzip` | `gzip.open(ruta, "rt", encoding="utf-8")` para leer un fichero comprimido como texto |
