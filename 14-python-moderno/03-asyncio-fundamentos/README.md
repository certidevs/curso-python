# Asyncio, fundamentos de programación asíncrona

| Programa | Qué enseña |
|---|---|
| `estados.py` | Veinte consultas a la vez con `TaskGroup` y las mismas, una detrás de otra |
| `bloqueo.py` | `time.sleep()` detiene todas las tareas; `asyncio.to_thread()` lo arregla |
| `fallo_grupo.py` | Un pedido falla, el grupo cancela el resto y `except*` recoge el error |
| `limite.py` | Una consulta que tarda demasiado se corta con `asyncio.timeout()` |
| `sin_await.py` | El aviso de una corrutina a la que le falta el `await` |
| `tu_turno.py` | El ejercicio del final, resuelto |

```bash
uv run python 14-python-moderno/03-asyncio-fundamentos/estados.py
```

`estados.py` tarda unos 21 segundos: 1 con el grupo y 20 en serie.
