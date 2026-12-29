# Módulo 2. Sintaxis

Tipos de datos, variables, operadores, decisiones, bucles, errores, funciones
y excepciones: la sintaxis de Python aplicada a las ventas de la semana.

| Lección | Carpeta |
|---|---|
| Tipos de datos: números, texto y booleanos | [`01-tipos-de-datos`](01-tipos-de-datos/) |
| Variables y números | [`02-variables`](02-variables/) |
| Operadores | [`03-operadores`](03-operadores/) |
| Decisiones y estructuras condicionales | [`04-condicionales`](04-condicionales/) |
| Bucles: recorrer datos con for y while | [`05-bucles`](05-bucles/) |
| Leer un mensaje de error | [`06-leer-errores`](06-leer-errores/) |
| Funciones: un cálculo con nombre | [`07-funciones`](07-funciones/) |
| Excepciones: apartar filas que fallan | [`08-excepciones`](08-excepciones/) |

Antes de ejecutar nada, desde la carpeta del repositorio:

```bash
uv sync
uv run python datos/descargar.py
```

Los cuadernos se leen y se ejecutan de arriba abajo. Los scripts se ejecutan
desde la raíz del repositorio, porque leen los datos de `datos/`. La
explicación de cada paso está en la lección del curso.

Además de las lecciones, esta carpeta tiene dos extras:

- [`chuleta.md`](chuleta.md): operadores, condiciones, bucles y funciones, en tabla.
- [`practicas/`](practicas/): dos ejercicios nuevos para rellenar, con su
  solución en `practicas/soluciones/`.
