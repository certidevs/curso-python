# Chuleta de la biblioteca estándar

Resumen rápido de los módulos del bloque en una página.

## Rutas, ficheros y formatos

| Módulo | Operación frecuente | Qué devuelve o hace |
|---|---|---|
| `pathlib` | `Path("datos") / "ventas.csv"` | Une rutas en cualquier sistema |
| `pathlib` | `ruta.name`, `ruta.stem`, `ruta.suffix` | Nombre, nombre sin extensión y extensión |
| `pathlib` | `sorted(carpeta.glob("*.csv"))` | Lista ordenada de ficheros del patrón |
| `pathlib` | `carpeta.mkdir(parents=True, exist_ok=True)` | Crea la carpeta sin fallar si existe |
| `csv` | `csv.DictReader(f, delimiter=";")` | Lee filas como diccionarios |
| `csv` | `encoding="utf-8-sig", newline=""` | Quita marca BOM y evita saltos extra |
| `csv` | `csv.DictWriter(f, fieldnames=...)` | Escribe cabecera y diccionarios como filas |
| `json` | `json.dumps(obj, ensure_ascii=False, indent=2)` | Convierte a texto JSON legible con tildes |
| `json` | `json.loads(texto)` / `json.load(f)` | Convierte JSON en datos de Python |
| `json` | `default=funcion` | Serializa tipos que JSON no admite |
| `pickle` | `pickle.dumps(obj)` / `pickle.dump(obj, f)` | Serializa objetos Python en binario (`"wb"`) |
| `pickletools` | `pickletools.dis(datos_bytes)` | Muestra instrucciones sin ejecutar código |

Usa `pickle` solo con ficheros escritos por tu propio programa. Para compartir datos usa JSON, CSV o Parquet.

## Fechas, tiempos y colecciones

| Módulo | Operación frecuente | Qué devuelve o hace |
|---|---|---|
| `datetime` | `datetime.strptime(texto, "%d/%m/%Y")` | Convierte texto a fecha según el formato |
| `datetime` | `fecha.strftime("%Y-%m-%d")` / `isoformat()` | Convierte fecha a texto |
| `datetime` | `fecha + timedelta(days=7)` | Suma o resta una duración |
| `zoneinfo` | `datetime.now(ZoneInfo("Europe/Madrid"))` | Hora actual con zona horaria |
| `time` | `time.perf_counter()` | Reloj preciso para cronometrar duraciones |
| `time` | `time.process_time()` | Solo tiempo de procesador (ignora esperas) |
| `timeit` | `min(timeit.repeat(fn, number=100, repeat=3))` | Mide una función repetida |
| `cProfile` | `with cProfile.Profile() as p:` | Localiza la función más lenta |
| `collections` | `Counter(lista).most_common(3)` | Cuenta frecuencias y ordena |
| `collections` | `defaultdict(list)` | Crea lista al acceder a clave nueva (cuidado al leer) |
| `collections` | `deque(maxlen=5)` | Cola acotada que conserva los últimos elementos |
| `collections` | `namedtuple("Canal", ["nombre", "euros"])` | Tupla inmutable con campos con nombre |

## Números, azar, estadística y texto

| Módulo | Operación frecuente | Qué devuelve o hace |
|---|---|---|
| `decimal` | `Decimal("12.95")` | Número exacto desde texto (no desde `float`) |
| `decimal` | `x.quantize(Decimal("0.01"), ROUND_HALF_UP)` | Redondeo de factura (mitades hacia arriba) |
| `math` | `math.ceil(x)`, `math.floor(x)`, `math.isclose(a, b)` | Techo, suelo y comparación segura de `float` |
| `random` | `random.seed(n)` | Fija la semilla justo antes de muestrear |
| `random` | `random.sample(lista, k=5)` | Muestra sin repetición |
| `random` | `random.shuffle(lista)` | Baraja la lista en su sitio y devuelve `None` |
| `secrets` | `secrets.token_urlsafe(8)` | Código aleatorio seguro para enlaces o cupones |
| `statistics` | `mean`, `median`, `stdev`, `quantiles(x, n=4)` | Resumen central, dispersión y cuartiles |
| `statistics` | `correlation(x, y, method="ranked")` | Correlación de Pearson o Spearman |
| `statistics` | `linear_regression(x, y)` | Pendiente (`slope`) y corte (`intercept`) |
| `re` | `re.search(patron, texto)` | Primera coincidencia o `None` |
| `re` | `re.findall(patron, texto)` | Lista con todas las coincidencias |
| `re` | `re.fullmatch(patron, texto)` | Exige que todo el texto encaje |
| `re` | `re.sub(patron, nuevo, texto)` | Sustituye las coincidencias |

## Sistema y procesos

| Módulo | Operación frecuente | Qué devuelve o hace |
|---|---|---|
| `sys` | `sys.argv` | Lista de argumentos (`sys.argv[0]` es el programa) |
| `sys` | `print("aviso", file=sys.stderr)` | Escribe avisos fuera de la salida normal |
| `sys` | `sys.exit(2)` | Termina con código de error distinto de 0 |
| `sys` | `sys.version_info < (3, 12)` | Comparación numérica de versión |
| `subprocess` | `subprocess.run(lista, capture_output=True, text=True, check=True)` | Ejecuta otro programa y avisa si falla |
| `os` | `entorno = os.environ.copy()` | Copia segura de variables para pasar en `env=` |
