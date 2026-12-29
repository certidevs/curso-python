# Un cliente de API para tus proyectos

`cliente.py` trae `ClienteApi`: pide JSON con un tiempo de espera, repite los fallos pasajeros, respeta `Retry-After` y apunta cada reintento con `logging`.

```python
from cliente import ClienteApi

with ClienteApi("https://api.frankfurter.dev") as api:
    print(api.get_json("/v2/rates", params={"base": "EUR", "quotes": "GBP"}))
```

Sus pruebas no usan la red:

```bash
uv run pytest 15-apis/plantillas
```
