# Protocolos y tipado estructural

Ejemplos de `Protocol`, `runtime_checkable` y protocolos genéricos en `protocolos.ipynb`, más `precios.py` para probar con `ty`.

```bash
uv run jupyter nbconvert --to notebook --execute --stdout 10-tipos/03-protocols/protocolos.ipynb > /dev/null
uv run python 10-tipos/03-protocols/precios.py
uv run ty check 10-tipos/03-protocols/precios.py
```

`precios.py` captura el `TypeError` al ejecutarse para llegar al final; `ty check` señala el tipo incompatible antes de ejecutar.
