# Testing con pytest

Las pruebas del clasificador, las reglas y el formulario del buzón de Brújula.

| Fichero | Qué enseña |
|---|---|
| `tests/test_clasificador.py` | La primera prueba y muchos casos con `parametrize` |
| `tests/test_reglas.py` | Datos de prueba con `fixture` y listas que no cambian |
| `tests/test_formulario.py` | El error esperado con `pytest.raises` y ficheros en `tmp_path` |
| `tests/test_decimales.py` | Comparar decimales con `approx` |
| `tests/test_pendientes.py` | `skip`, `xfail` y la marca `lento` |
| `tests/conftest.py` y `tests/test_conftest.py` | Una `fixture` que comparten todas las pruebas y se limpia al final |

```bash
uv run pytest 12-testing/01-testing-pytest
uv run pytest 12-testing/01-testing-pytest -m "not lento"
uv run pytest 12-testing/01-testing-pytest --cov=buzon --cov-report=term-missing
```

Una prueba sale como `skipped` y otra como `xfailed` a propósito.
