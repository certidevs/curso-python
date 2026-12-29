# Chuleta de sistema de tipos, protocolos y Pydantic

## Type hints más frecuentes

| Anotación | Qué expresa |
|---|---|
| `str`, `int`, `float`, `bool` | Tipos básicos |
| `list[str]`, `set[int]` | Colección con tipo de elemento |
| `dict[str, float]` | Diccionario con clave y valor tipados |
| `tuple[float, float]` | Pareja fija de decimales |
| `str \| None` | Texto o ausencia de valor |
| `Literal["envio", "cobro"]` | Solo esos valores concretos |
| `Callable[[float], float]` | Función que recibe `float` y devuelve `float` |
| `type Carrito = dict[str, int]` | Alias de tipo con nombre |
| `class Pedido(TypedDict):` | Diccionario con claves y tipos fijos |
| `def primero[T](xs: list[T]) -> T:` | Función genérica |

Comprueba tus tipos desde la terminal con `uv run ty check fichero.py` o `uv run mypy fichero.py`.

## Protocolos (tipado estructural)

| Pieza | Para qué sirve |
|---|---|
| `class Lector(Protocol):` | Declara los atributos y métodos exigidos sin herencia |
| `@runtime_checkable` | Permite preguntar `isinstance(obj, Protocolo)` al ejecutar |
| `class Fuente[T](Protocol):` | Protocolo genérico |
| `def mas_caro[T: ConPrecio](xs: list[T]) -> T:` | Tipo genérico acotado a un protocolo |

`isinstance` con `@runtime_checkable` solo comprueba que exista el método, no su firma; usa `ty` para eso.

## Pydantic

| Tarea | Cómo se escribe |
|---|---|
| Definir modelo | `class Envio(BaseModel):` |
| Restricciones y descripción | `Field(ge=1, le=5, description="...")` |
| Validar JSON en texto | `Envio.model_validate_json(texto)` |
| Validar diccionario | `Envio.model_validate(datos)` |
| Volver a diccionario compatible con JSON | `envio.model_dump(mode="json")` |
| Volver a texto JSON | `envio.model_dump_json(exclude_none=True)` |
| Validar un campo antes o después | `@field_validator("campo", mode="before")` |
| Validar varios campos a la vez | `@model_validator(mode="after")` |
| Rechazar campos desconocidos | `model_config = ConfigDict(extra="forbid")` |
| Generar JSON Schema | `Envio.model_json_schema()` |

## Obligatorio frente a optativo en Pydantic

| Declaración | ¿Admite `None`? | ¿Se puede omitir? |
|---|---|---|
| `telefono: str` | No | No |
| `telefono: str \| None` | Sí | No |
| `telefono: str \| None = None` | Sí | Sí |
| `telefono: str = "sin teléfono"` | No | Sí |
