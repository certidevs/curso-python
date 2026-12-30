# Chuleta de objetos en Python

| Necesidad | Sintaxis | Detalle |
|---|---|---|
| Definir una clase | `class Pedido:` | La clase reúne datos y métodos |
| Crear un objeto | `pedido = Pedido(...)` | La clase se llama como una función |
| Inicializar | `def __init__(self, numero):` | Guarda los datos iniciales |
| Acceder a la instancia | `self.numero` | Distingue el objeto actual |
| Atributo de clase | `moneda = "EUR"` dentro de la clase | Lo comparten todos los objetos |
| Atributo de instancia | `self.canal = canal` dentro de `__init__` | Cada objeto guarda el suyo |
| Lista por objeto | `self.lineas = [] if lineas is None else lineas` | Evita compartir una lista por defecto |
| Aviso de uso interno | `self._precio` | Es una convención, no una barrera |
| Leer una propiedad | `@property` sobre el getter | Se lee como un atributo |
| Validar una asignación | `@precio.setter` | Guarda en `self._precio` |
| Propiedad de solo lectura | `@property` sin setter | La asignación lanza `AttributeError` |
| Nombre interno | `self.__coste` | Python aplica `name mangling` |
| Texto para leer | `def __str__(self):` | Lo usa `print()` |
| Texto para depurar | `def __repr__(self):` | Lo usan `repr()` y las listas |
| Igualdad | `def __eq__(self, otro):` | Devuelve `NotImplemented` si no sabe comparar |
| Conjuntos y claves | `__hash__` | Al definir `__eq__`, el objeto deja de valer en un `set` o como clave |
| Orden | `def __lt__(self, otro):` | `sorted()` usa `<` |
| Completar comparaciones | `@total_ordering` | Necesita `__eq__` y `__lt__` |
| Longitud | `def __len__(self):` | Activa `len(objeto)` |
| Recorrido | `def __iter__(self):` | Devuelve `iter(self.lineas)` |
| Acceso por posición | `def __getitem__(self, indice):` | Activa `objeto[indice]` |
| Gestión de recurso | `__enter__` y `__exit__` | Activan el bloque `with` |
| Heredar | `class PedidoWeb(Pedido):` | La derivada es un tipo de la base |
| Reutilizar la base | `super().__init__(...)` | Conserva la inicialización común |
| Comprobar el tipo | `isinstance(objeto, Pedido)` | Acepta también las derivadas |
| Método obligatorio | `@abstractmethod` | Impide instanciar una derivada incompleta |
| Composición | `self.lineas = lineas` | Un objeto guarda otros objetos |
| Mixin | `class Pedido(GuardableEnJson):` | Aporta una capacidad reutilizable |
| Orden de bases | `Pedido.__mro__` | El MRO decide qué método gana |
