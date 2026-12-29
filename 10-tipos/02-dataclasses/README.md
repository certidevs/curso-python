# Dataclasses

Los mensajes del buzón de Brújula, primero como diccionarios y después como clases de datos.

| Fichero | Qué enseña |
|---|---|
| `clave.py` | Una clave mal escrita en un diccionario, que Python no avisa |
| `buzon/mensajes.py` | La clase `Mensaje` con `@dataclass(frozen=True)`, sus tipos y sus métodos |
| `espera.py` | Los mensajes del CSV convertidos en objetos y cuánto lleva esperando cada urgente |
| `pruebas.py` | Lo que una dataclass no comprueba y el error al cambiar un objeto congelado |
| `opciones.py` | `order`, `field(default_factory=...)`, `__post_init__` y `asdict` |
| `estado_pedido.py` | Un `StrEnum` para los estados de un pedido |

```bash
uv run python 10-tipos/02-dataclasses/espera.py
uv run python 10-tipos/02-dataclasses/opciones.py
```

`pruebas.py` termina con un `FrozenInstanceError` a propósito.
