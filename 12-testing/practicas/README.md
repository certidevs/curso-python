# Prácticas del módulo 12

Dos ejercicios nuevos con pruebas reales: el primero valida una función de
descuento y el segundo comprueba un resumen y un aviso sin usar un servidor.

| Práctica | Qué resuelve |
|---|---|
| `practica_1.py` | `TestCase`, `subTest`, `assertEqual` y `assertRaises` |
| `practica_2.py` | Filtración y reducción de ventas, `patch` y comprobación de llamadas |

Rellena las funciones donde pone `raise NotImplementedError`. Las pruebas están
al final y fallan hasta que resuelves el ejercicio. Ejecuta:

```bash
uv run python 12-testing/practicas/practica_1.py
uv run python 12-testing/practicas/practica_2.py
```

También puedes reunirlas con pytest:

```bash
uv run pytest -q -o python_files='practica_*.py' 12-testing/practicas
```

Las soluciones están en `soluciones/` y pasan con las mismas pruebas.
