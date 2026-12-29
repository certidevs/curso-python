# JSON: datos dentro de datos

`json.ipynb`: convierte datos con `json`, monta ocho pedidos de Brújula en `pedidos_web.json`, trata campos opcionales y aplana las líneas.

```bash
uv run jupyter nbconvert --to notebook --execute --stdout 04-biblioteca-estandar/03-json/json.ipynb > /dev/null
```

Al ejecutarlo crea `config.json` y `pedidos_web.json` en esta carpeta (no se suben al repositorio).
