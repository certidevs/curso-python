# Combinación de Selenium con Beautiful Soup

Siete scripts que comparan Requests frente a Selenium con JavaScript, consultan una API JSON y usan esperas explícitas. Todos necesitan conexión a internet y los de Selenium requieren Google Chrome.

| Script | Qué hace | Orden |
|---|---|---|
| `sin_navegador.py` | Comprueba que Requests ve cero citas cuando las genera JavaScript | `uv run python 13-web-scraping/06-beautiful-soup-combinacion-selenium/sin_navegador.py` |
| `con_selenium.py` | Abre Chrome sin ventana, espera las citas y las analiza con Beautiful Soup | `uv run python 13-web-scraping/06-beautiful-soup-combinacion-selenium/con_selenium.py` |
| `api_citas.py` | Pide directamente la API JSON de `quotes.toscrape.com` sin navegador | `uv run python 13-web-scraping/06-beautiful-soup-combinacion-selenium/api_citas.py` |
| `espera.py` | Usa `WebDriverWait` en una página que tarda en cargar | `uv run python 13-web-scraping/06-beautiful-soup-combinacion-selenium/espera.py` |
| `siguiente.py` | Pulsa el enlace siguiente y espera con `staleness_of` | `uv run python 13-web-scraping/06-beautiful-soup-combinacion-selenium/siguiente.py` |
| `scroll.py` | Desplaza la página con JavaScript y espera nuevas citas | `uv run python 13-web-scraping/06-beautiful-soup-combinacion-selenium/scroll.py` |
| `enlaces_renderizados.py` | Pasa `driver.page_source` a Beautiful Soup para listar enlaces | `uv run python 13-web-scraping/06-beautiful-soup-combinacion-selenium/enlaces_renderizados.py` |
