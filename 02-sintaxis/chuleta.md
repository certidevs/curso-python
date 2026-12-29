# Chuleta del módulo 2

## Tipos y conversiones

| Orden | Qué hace |
|---|---|
| `type(x)` | El tipo del valor |
| `len(texto)` | Cuántos caracteres tiene |
| `texto.strip()`, `texto.capitalize()` | Quita los espacios de los extremos y deja la primera letra en mayúscula |
| `"€" in texto`, `texto.split(" ")` | Busca y divide un texto |
| `texto.replace(" €", "")`, `texto.replace(",", ".")` | Limpia un precio |
| `float(...)`, `int(...)`, `str(...)` | Convierte entre tipos |
| `f"{total:,.2f}"`, `f"{p:.1%}"` | Formatea con comas, decimales o porcentaje |

## Operadores

| Orden | Qué hace |
|---|---|
| `+ - * /` | Suma, resta, multiplicación y división |
| `//`, `%` | Cociente entero y resto: `50 // 12` es 4 y `50 % 12` es 2 |
| `==`, `!=`, `<`, `<=`, `>`, `>=` | Comparaciones |
| `and`, `or`, `not` | Combinan condiciones |
| `0 <= descuento <= 1` | Una condición por los dos lados |
| `math.isclose(a, b)` | Compara decimales con tolerancia, no con `==` |

Agrupa el descuento con paréntesis: `unidades * precio * (1 - descuento)`.
Sin ellos, `unidades * precio - descuento` resta el descuento una sola vez.

## Decisiones y bucles

| Orden | Qué hace |
|---|---|
| `if` / `elif` / `else` | Una sola rama se ejecuta |
| `for venta in ventas` | Una vuelta por cada fila |
| `range(3)` | Los números 0, 1 y 2 |
| `continue` | Termina la vuelta actual y pasa a la siguiente |
| `break` | Sale del bucle ahora mismo |
| `while indice < len(ventas)` | Repite mientras se cumpla la condición |

El acumulador se inicializa fuera del bucle: `total = 0` antes del `for` y
`total += venta["importe"]` dentro. Si lo reinicias dentro, solo queda la
última fila.

## Funciones y errores

| Orden | Qué hace |
|---|---|
| `def nombre(parametro, otro=0.0):` | Define una función con valor por defecto |
| `def sumar(*importes):` | Recibe cualquier número de argumentos |
| `def registrar(importe, historial=None):` | Evita el valor por defecto mutable |
| `try` / `except ValueError` | Apartar las filas que fallan |
| `else` / `finally` | Solo cuando no falla / siempre, falle o no |
| `raise ValueError("...")` | Levantar tu propio error |

La última línea de un mensaje de error dice el motivo. Busca primero el
nombre, el tipo o la operación que menciona.
