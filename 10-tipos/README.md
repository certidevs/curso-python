# Módulo 10. Sistema de tipos

Anota tus funciones con *type hints*, define contratos estructurales con `Protocol` y valida datos externos y esquemas JSON con Pydantic.

| Lección | Carpeta | Qué hace |
|---|---|---|
| Type hints en Python | [`01-type-hints`](01-type-hints/) | Anota parámetros, resultados, `Literal`, `TypedDict` y genéricos para comprobarlos con `ty` y `mypy` |
| Dataclasses | [`02-dataclasses`](02-dataclasses/) | Define clases de datos con `@dataclass`, `frozen`, `field`, `StrEnum` y métodos propios |
| Protocolos y tipado estructural | [`03-protocols`](03-protocols/) | Define interfaces por estructura con `Protocol`, `runtime_checkable` y genéricos |
| Pydantic para validación de datos | [`04-pydantic`](04-pydantic/) | Valida el formulario de Brújula con `BaseModel`, `Field` y validadores propios |
| Del modelo al esquema JSON | [`05-pydantic-esquemas`](05-pydantic-esquemas/) | Genera JSON Schema con `model_json_schema()`, anida modelos y separa el campo que admite `None` del que puede faltar |

Además de las lecciones, esta carpeta tiene dos extras:

- [`chuleta.md`](chuleta.md): *type hints*, protocolos y Pydantic, en tabla.
- [`practicas/`](practicas/): dos prácticas nuevas con sus comprobaciones y su solución en `practicas/soluciones/`.
