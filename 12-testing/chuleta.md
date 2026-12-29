# Chuleta de testing

| Necesidad | pytest | unittest |
|---|---|---|
| Descubrir | `test_*.py` y funciones `test_*` | Clases `TestCase` y métodos `test_*` |
| Comprobar igualdad | `assert resultado == esperado` | `self.assertEqual(resultado, esperado)` |
| Esperar un error | `with pytest.raises(Error):` | `with self.assertRaises(Error):` |
| Repetir casos | `@pytest.mark.parametrize(...)` | `with self.subTest(caso=caso):` |
| Preparar datos | `@pytest.fixture` | `setUp` y `tearDown` |
| Carpeta temporal | `tmp_path` | `tempfile.mkdtemp` |
| Fallo esperado | `@pytest.mark.xfail(reason=...)` | `@unittest.expectedFailure` |
| Ejecutar | `uv run pytest -v` | `uv run python -m unittest discover -s tests -v` |

`pytest` ejecuta las clases `TestCase` sin reescribirlas. En `patch`, usa el
módulo donde el código probado busca la función, no necesariamente donde se
definió.
