# Módulo 15. APIs externas

Pide datos a una API, valida lo que llega, reintenta los fallos pasajeros, haz varias consultas a la vez y prueba todo sin usar la red.

| Lección | Carpeta | Qué hace |
|---|---|---|
| Pedir datos a una API | [`01-analisis-api-http`](01-analisis-api-http/) | Pide tipos de cambio con `requests`, rellena los días sin dato y guarda la respuesta |
| Pedir datos con HTTPX2 y validarlos | [`02-api-httpx`](02-api-httpx/) | Pide el tiempo de Ordesa y comprueba la respuesta con Pydantic |
| Reintentar cuando toca | [`03-reintentos-api`](03-reintentos-api/) | Repite solo los fallos que se pasan solos, con esperas cada vez más largas |
| Varias consultas a la vez | [`04-api-asincrona`](04-api-asincrona/) | Pregunta por 20 pedidos a la vez con `asyncio` y pone un tope |
| Leer una respuesta según llega | [`05-respuesta-por-trozos`](05-respuesta-por-trozos/) | Escribe un chat palabra a palabra y lee ficheros grandes con generadores |
| Claves y ajustes fuera del código | [`06-configuracion-secretos`](06-configuracion-secretos/) | Lee los ajustes de `.env` y no enseña la clave |
| Probar sin usar la red | [`07-testing-httpx`](07-testing-httpx/) | Prueba reintentos y peticiones asíncronas con respuestas escritas a mano |
| Registrar lo que ocurre | [`08-logging-aplicaciones`](08-logging-aplicaciones/) | Guarda avisos y errores en JSON Lines y los consulta |
| Tu programa como una orden | [`09-cli-typer`](09-cli-typer/) | Convierte el buzón en una orden de terminal con opciones y ayuda |
| Dónde encaja un modelo | [`10-modelo-ia-integracion`](10-modelo-ia-integracion/) | Mide un clasificador de reglas y lo cambia por otro sin tocar el resto |

## La tienda local

Las lecciones 3, 4, 5 y 8 preguntan a `tienda_local.py`, un servidor de prueba que se abre en tu ordenador y falla cuando tú quieres. Déjalo abierto en una terminal, ejecuta los ejemplos en otra y ciérralo con `Ctrl+C`:

```bash
uv run python 15-apis/03-reintentos-api/tienda_local.py
```

El servidor es el mismo en las cuatro lecciones y lee `datos/pedidos_2025.csv`, los pedidos de 2025 que usa el buzón de mensajes.

Las dos primeras lecciones preguntan a dos servicios públicos y gratuitos, así que necesitan conexión. Ningún ejemplo llama a un modelo de IA ni gasta dinero.

Además de las lecciones, esta carpeta tiene tres extras:

- [`chuleta.md`](chuleta.md): peticiones, reintentos, `asyncio`, ajustes, pruebas y Typer, en tabla.
- [`plantillas/`](plantillas/): un cliente de API con tiempo de espera, reintentos y registro, para tus proyectos.
- [`practicas/`](practicas/): dos prácticas nuevas con sus comprobaciones y su solución en `practicas/soluciones/`.
