# Chuleta de web scraping con Beautiful Soup

## Antes y durante la petición (`requests` y `urllib`)

| Tarea | Orden |
|---|---|
| Leer `robots.txt` | `reglas = RobotFileParser(url_robots); reglas.read()` |
| Comprobar permiso y pausa | `reglas.can_fetch(agente, url)` / `reglas.crawl_delay(agente)` |
| Completar enlace relativo | `urljoin(url_base, enlace["href"])` |
| Sesión con `User-Agent` | `sesion = requests.Session(); sesion.headers["User-Agent"] = agente` |
| Petición con tope y control | `r = sesion.get(url, timeout=10); r.raise_for_status()` |
| Autenticación básica | `sesion.get(url, auth=("usuario", "clave"))` |
| Autenticación digest | `sesion.get(url, auth=HTTPDigestAuth("usuario", "clave"))` |
| Token JWT | `headers={"Authorization": f"Bearer {token}"}` |
| Detectar redirección | `sesion.get(url, allow_redirects=False, timeout=10)` |

## Árbol y selectores (`bs4`)

| Necesitas | Orden |
|---|---|
| Analizar bytes HTML | `soup = BeautifulSoup(respuesta.content, "html.parser")` |
| Primera coincidencia / todas | `soup.find("p", class_="aviso")` / `soup.find_all("p", class_="aviso")` |
| Por selector CSS | `soup.select("li.item.destacado")` / `soup.select_one("#lista")` |
| Atributo contiene / empieza / acaba | `[attr*='x']`, `[attr^='x']`, `[attr$='x']` |
| Excluir una clase | `li.producto:not(.agotado)` |
| Leer texto limpio | `etiqueta.get_text(strip=True)` |
| Leer atributo sin `KeyError` | `etiqueta.get("href")` |
| Comprobar una clase | `"oferta" in etiqueta["class"]` (`class` es una lista) |
| Buscar comentarios | `soup.find_all(string=lambda t: isinstance(t, Comment))` |

Si no coincide nada, `find()` y `select_one()` devuelven `None`, y `find_all()` y `select()` devuelven `[]`.

## Selenium cuando JavaScript pinta los datos

| Tarea | Orden |
|---|---|
| Chrome sin ventana | `opciones = Options(); opciones.add_argument("--headless=new")` |
| Espera explícita | `WebDriverWait(driver, 10).until(EC.presence_of_element_located((By.CSS_SELECTOR, "div.quote")))` |
| Esperar cambio de página | `espera.until(EC.staleness_of(elemento_anterior))` |
| Pasar HTML a Beautiful Soup | `BeautifulSoup(driver.page_source, "html.parser")` |
| Cerrar navegador | `driver.quit()` |

Antes de abrir un navegador, revisa en la pestaña *Network* (*Fetch/XHR*) si existe una API JSON que puedas consultar con `requests`.

## Limpieza y tablas (`pandas`)

| Tarea | Orden |
|---|---|
| Tabla HTML directa | `pd.read_html(io.StringIO(html), decimal=",", thousands=".")` |
| Apilar tablas | `pd.concat([df_a, df_b], ignore_index=True)` |
| Cruzar por clave | `df_productos.merge(resumen, on="producto_id", how="left")` |
| Precio europeo a `float` | `float(texto.replace("€", "").replace(".", "").replace(",", "."))` |
| Fecha española | `datetime.strptime(texto.strip(), "%d/%m/%Y")` |
