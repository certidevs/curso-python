# Hilos y procesos para ir más rápido

| Programa | Qué enseña |
|---|---|
| `esperas.py` | Ocho esperas de un segundo, en serie y con hilos |
| `simular.py` | Un cálculo largo en serie, con hilos y con procesos |
| `tarea_pequena.py` | Una tarea tan corta que los procesos la hacen más lenta |
| `sin_main.py` | El error al crear procesos sin `if __name__ == "__main__":` |
| `sin_main_corregido.py` | El mismo programa, corregido |
| `tu_turno.py` | El ejercicio del final, resuelto con dos trabajadores |

```bash
uv run python 14-python-moderno/04-procesos-paralelos/simular.py
```

`sin_main.py` termina con `BrokenProcessPool` a propósito. Para medir la edición de Python sin GIL:

```bash
uv run --no-project --python 3.14t 14-python-moderno/04-procesos-paralelos/simular.py
```
