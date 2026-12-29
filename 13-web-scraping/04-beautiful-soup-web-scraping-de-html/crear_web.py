import csv
from pathlib import Path

DATOS = Path("datos") if Path("datos").is_dir() else Path(__file__).resolve().parents[2] / "datos"

POR_PAGINA = 12
ESTILO = (
    "<style>body{font-family:sans-serif;margin:24px 40px}"
    "article{display:flex;gap:24px;align-items:baseline}"
    "h2{width:320px;font-size:18px;margin:8px 0}</style>"
)

with (DATOS / "productos.csv").open(encoding="utf-8", newline="") as fichero:
    productos = list(csv.DictReader(fichero))

web = Path(__file__).resolve().parent / "web"
web.mkdir(exist_ok=True)
paginas = [productos[i : i + POR_PAGINA] for i in range(0, len(productos), POR_PAGINA)]

for numero, grupo in enumerate(paginas, start=1):
    fichas = ""
    for p in grupo:
        precio = f"{float(p['precio']):.2f}".replace(".", ",")
        fichas += (
            f'<article class="producto"><h2>{p["producto"]}</h2>'
            f'<p class="categoria">{p["categoria"]}</p>'
            f'<p class="precio">{precio} €</p></article>\n'
        )
    if numero < len(paginas):
        fichas += f'<a rel="next" href="catalogo_{numero + 1}.html">Siguiente</a>\n'
    (web / f"catalogo_{numero}.html").write_text(
        f'<!doctype html><meta charset="utf-8">{ESTILO}\n{fichas}', encoding="utf-8"
    )

reglas = "User-agent: *\nDisallow: /cuenta/\nCrawl-delay: 1\n"
(web / "robots.txt").write_text(reglas, encoding="utf-8")
print("Páginas creadas:", len(paginas))
