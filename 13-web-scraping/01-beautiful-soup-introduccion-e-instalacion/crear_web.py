from pathlib import Path

web = Path(__file__).resolve().parent / "web"
web.mkdir(exist_ok=True)

pagina = """<!doctype html>
<html lang="es">
<head><meta charset="utf-8"><title>Mapa plegable Pirineos</title></head>
<body>
<h2>Mapa plegable Pirineos</h2>
<p class="precio">13,50 €</p>
<p class="aviso">Quedan 3 unidades</p>
</body>
</html>
"""
(web / "mapa.html").write_text(pagina, encoding="utf-8")
(web / "robots.txt").write_text("User-agent: *\nDisallow: /cuenta/\n", encoding="utf-8")
print("Web creada en", web)
