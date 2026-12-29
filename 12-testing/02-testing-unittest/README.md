# Pruebas con unittest

| Fichero | Qué enseña |
|---|---|
| `tests/test_pedidos.py` | `TestCase`, `setUp`, `subTest` y `assertRaises` |
| `tests/test_avisos.py` | `patch`, para probar un aviso sin enviar el correo |

```bash
uv run python -m unittest discover -s 12-testing/02-testing-unittest/tests -t 12-testing/02-testing-unittest -v
```

`pytest` ejecuta las mismas pruebas sin cambiarlas:

```bash
uv run pytest 12-testing/02-testing-unittest
```
