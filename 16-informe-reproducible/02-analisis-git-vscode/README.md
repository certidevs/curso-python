# Guardar versiones con Git en VS Code

Esta lección no tiene cuaderno. Aquí está el fichero sobre el que se practica:

- `informe.py`: el informe de la semana, tal como queda al acabar la lección.
  Suma la columna `importe` de `datos/ventas_semana.csv` y cuenta los pedidos.
  Cámbialo, mira la diferencia, descarta el cambio y confirma una versión con un
  mensaje que se entienda.

```bash
uv run python 16-informe-reproducible/02-analisis-git-vscode/informe.py
```

Las órdenes de Git que se usan en la lección:

```bash
# Presentarte a Git, una sola vez por ordenador
git config --global user.name "Tu nombre"
git config --global user.email "tu@correo.com"

# Comprobar que está instalado y con qué nombre firma
git --version
git config user.name

# El repositorio de la lección se crea desde el panel de control de código de
# VS Code, con Initialize Repository, que equivale a esto:
git init
```

Y el `.gitignore` de esa carpeta, con lo que Git no debe guardar:

```text
.venv/
.env
datos/ventas.csv
```

Este repositorio ya trae su propio `.gitignore`, en la carpeta de arriba.
