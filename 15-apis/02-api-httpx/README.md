# Pedir datos con HTTPX2 y validarlos

El tiempo que hizo en Ordesa, pedido a un archivo meteorológico público.

| Fichero | Qué enseña |
|---|---|
| `ruta.py` | La dirección, los parámetros y las partes de la respuesta |
| `nieve.py` y `nieve_comprobada.py` | Una medida que no existe, sin comprobar el estado y con `raise_for_status()` |
| `ordesa.py` y `buzon/tiempo.py` | La respuesta validada con Pydantic |
| `respuesta_recortada.py` | El aviso de Pydantic cuando faltan datos |
| `varios_dias.py` | Varias peticiones con el mismo `Client` |
| `aviso.py` | Una petición `POST` montada sin enviarla |

```bash
uv run python 15-apis/02-api-httpx/ruta.py
uv run python 15-apis/02-api-httpx/ordesa.py
uv run pytest 15-apis/02-api-httpx
```

`nieve.py` y `nieve_comprobada.py` terminan con un error a propósito. Las pruebas no usan la red.
