# Chuleta del módulo 15

## Peticiones y respuestas

| Orden | Qué hace |
|---|---|
| `httpx2.get(url, params=..., timeout=10)` | Pide datos y limita la espera |
| `httpx2.Client(base_url=..., timeout=10)` | Reutiliza una conexión y aplica ajustes |
| `respuesta.raise_for_status()` | Lanza `HTTPStatusError` si el estado es de error |
| `respuesta.json()`, `respuesta.text` | Lee el cuerpo en JSON o texto |
| `httpx2.Request("POST", url, json=...)` | Monta una petición sin enviarla |
| `httpx2.stream("GET", url)` | Abre una respuesta para leerla por trozos |

## Reintentos y asincronía

| Orden | Qué hace |
|---|---|
| `for intento in range(1, intentos + 1):` | Limita el número de intentos |
| `error.response.status_code in (429, 500, 502, 503, 504)` | Selecciona los fallos repetibles |
| `error.response.headers["Retry-After"]` | Lee la espera que pide la API |
| `async def`, `await` | Define y pausa una corrutina |
| `async with httpx2.AsyncClient(...)` | Abre y cierra un cliente asíncrono |
| `await asyncio.gather(*tareas)` | Reúne resultados en el orden de las tareas |
| `async with asyncio.Semaphore(n):` | Limita las peticiones simultáneas |
| `async for trozo in respuesta.aiter_text():` | Lee una respuesta asíncrona por trozos |

## Configuración y pruebas

| Orden | Qué hace |
|---|---|
| `class Ajustes(BaseSettings):` | Lee y valida variables de entorno |
| `SecretStr` | Evita mostrar una clave al imprimir los ajustes |
| `httpx2.MockTransport(manejador)` | Simula respuestas o errores sin red |
| `monkeypatch.setattr(...)` | Cambia una dependencia solo durante una prueba |
| `pytest.raises(...)` | Comprueba el error esperado |
| `logger.warning(...)`, `logger.exception(...)` | Registra un aviso o el error completo |

## Terminal y modelos

| Orden | Qué hace |
|---|---|
| `@app.command()` | Convierte una función en una orden de Typer |
| `typer.Option(...)`, `typer.Argument(...)` | Declara opciones y argumentos |
| `raise typer.Exit(code=1)` | Devuelve un código de error |
| `class Clasificador(Protocol):` | Define el contrato de un clasificador |
| `yield valor` | Entrega un valor y pausa un generador |

No registres claves, correos ni textos de clientes. Usa respuestas falsas en las pruebas y no repitas peticiones que crean o cobran algo.
