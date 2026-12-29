# Fechas y horas con datetime

`datetime.ipynb`: crea fechas y horas, lee y escribe formatos, resuelve fechas ambiguas, calcula duraciones y convierte zonas horarias.

```bash
uv run jupyter nbconvert --to notebook --execute --stdout 04-biblioteca-estandar/04-datetime/datetime.ipynb > /dev/null
```

En Windows, si `ZoneInfo` lanza `ZoneInfoNotFoundError`, añade el paquete `tzdata`.
