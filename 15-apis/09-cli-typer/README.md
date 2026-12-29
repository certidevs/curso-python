# Tu programa como una orden

El buzón convertido en la orden `buzon`, con dos subórdenes: `hoy` y `revisar`. Está declarada en el `pyproject.toml` de esta carpeta:

```bash
uv run --project 15-apis/09-cli-typer buzon --help
uv run --project 15-apis/09-cli-typer buzon hoy --limite 2
uv run --project 15-apis/09-cli-typer buzon revisar datos/formulario.jsonl --json
uv run pytest 15-apis/09-cli-typer
```

`revisar` termina con el código 1 cuando hay envíos rechazados, para que otro programa se entere.
