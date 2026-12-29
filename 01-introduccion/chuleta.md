# Chuleta del módulo 1

## Primeras órdenes

| Orden | Qué hace |
|---|---|
| `uv sync` | Crea el entorno y baja las bibliotecas |
| `uv run python datos/descargar.py` | Descarga y descomprime los datos de Brújula |
| `uv run python <script>` | Ejecuta un script con el entorno del proyecto |
| Mayús + Intro | Ejecuta la celda y pasa a la siguiente |
| Ctrl + Intro | Ejecuta la celda y se queda en ella |
| *Restart* y *Run All* | Reinicia el kernel y ejecuta todo de arriba abajo |

## Leer y mirar un CSV con pandas

| Orden | Qué hace |
|---|---|
| `pd.read_csv("datos/ventas_semana.csv")` | Lee el fichero en un DataFrame |
| `ventas.shape` | Filas y columnas |
| `ventas.head(3)` | Las tres primeras filas |
| `ventas.info()` | Columnas, tipos y valores vacíos |
| `ventas["importe"].sum()` | Suma una columna |
| `len(ventas)` | Número de filas |
| `ventas["pedido_id"].nunique()` | Pedidos distintos, no filas |

## Agrupar y responder

| Orden | Qué hace |
|---|---|
| `ventas.groupby("canal")` | Agrupa por canal |
| `.agg(pedidos=("pedido_id", "nunique"))` | Pedidos distintos por grupo |
| `.agg(importe=("importe", "sum"))` | Importe sumado por grupo |
| `canales["por_pedido"] = canales["importe"] / canales["pedidos"]` | Gasto medio por pedido |
| `canales.round(1)` | Redondea la tabla para mostrarla |
| `euros.plot.barh(...)` | Gráfico de barras horizontales |
| `plt.savefig("gasto_por_pedido.png")` | Guarda el gráfico en un fichero |
| `canales.round(2).to_csv("canales_semana.csv")` | Guarda la tabla en un CSV |

La media por fila y la media por pedido no son lo mismo: una fila es un
producto vendido y un pedido puede llevar varios. Redondea al final, no en
cada paso.
