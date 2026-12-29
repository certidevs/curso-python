from dataclasses import asdict, dataclass, field


@dataclass(order=True)
class Tarea:
    prioridad: int
    titulo: str
    etiquetas: list[str] = field(default_factory=list)


@dataclass
class Linea:
    producto: str
    unidades: int
    precio: float
    total: float = field(init=False)

    def __post_init__(self) -> None:
        if self.unidades <= 0:
            raise ValueError("las unidades deben ser positivas")
        self.total = self.unidades * self.precio


tareas = [Tarea(3, "archivar"), Tarea(1, "llamar"), Tarea(2, "revisar")]
print([tarea.titulo for tarea in sorted(tareas)])
print(Tarea(1, "llamar") == Tarea(1, "llamar"))
tareas[0].etiquetas.append("oficina")
print(tareas[0].etiquetas, tareas[1].etiquetas)

print(asdict(Linea("botas", 2, 59.5)))
try:
    Linea("botas", 0, 59.5)
except ValueError as error:
    print("Error:", error)
