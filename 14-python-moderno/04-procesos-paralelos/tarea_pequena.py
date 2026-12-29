import time
from concurrent.futures import ProcessPoolExecutor


def con_iva(importe: float) -> float:
    return round(importe * 1.21, 2)


if __name__ == "__main__":
    importes = [46.62, 13.5, 89.7, 153.3, 25.9, 129.9, 84.9, 54.9]

    inicio = time.perf_counter()
    res_seq = [con_iva(x) for x in importes]
    t_seq = (time.perf_counter() - inicio) * 1000

    inicio = time.perf_counter()
    with ProcessPoolExecutor(max_workers=4) as pool:
        res_proc = list(pool.map(con_iva, importes))
    t_proc = (time.perf_counter() - inicio) * 1000

    print(f"En serie: {t_seq:.3f} ms")
    print(f"ProcessPool(4): {t_proc:.1f} ms")
    print(f"Mismo resultado: {res_seq == res_proc}")
