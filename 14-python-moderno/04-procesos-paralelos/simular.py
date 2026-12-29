import csv
import random
import time
from concurrent.futures import ProcessPoolExecutor, ThreadPoolExecutor
from pathlib import Path

with open(Path("datos/ventas_semana.csv"), encoding="utf-8") as fichero:
    IMPORTES = [float(fila["importe"]) for fila in csv.DictReader(fichero)]

N_FILAS = len(IMPORTES)
REPETICIONES = 20_000
SEMILLAS = list(range(8))


def simular_semilla(semilla: int) -> tuple[float, float]:
    azar = random.Random(semilla)
    minimo = float("inf")
    maximo = float("-inf")
    for _ in range(REPETICIONES):
        total = sum(azar.choices(IMPORTES, k=N_FILAS))
        if total < minimo:
            minimo = total
        if total > maximo:
            maximo = total
    return round(minimo, 2), round(maximo, 2)


def medir(nombre: str, ejecutar) -> None:
    ejecutar()
    tiempos = []
    resultado = []
    for _ in range(3):
        inicio = time.perf_counter()
        resultado = ejecutar()
        tiempos.append(time.perf_counter() - inicio)
    peor = min(r[0] for r in resultado)
    mejor = max(r[1] for r in resultado)
    print(f"{nombre:15s}: min={min(tiempos):.2f} s | {peor:.2f} € a {mejor:.2f} €")


if __name__ == "__main__":
    medir("En serie", lambda: [simular_semilla(s) for s in SEMILLAS])
    with ThreadPoolExecutor(max_workers=4) as pool:
        medir("ThreadPool(4)", lambda: list(pool.map(simular_semilla, SEMILLAS)))
    with ProcessPoolExecutor(max_workers=4) as pool:
        medir("ProcessPool(4)", lambda: list(pool.map(simular_semilla, SEMILLAS)))
