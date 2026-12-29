import time
from concurrent.futures import ThreadPoolExecutor


def consultar(pedido_id: int) -> str:
    time.sleep(1)
    return f"Pedido {pedido_id}: ok"


if __name__ == "__main__":
    ids = list(range(54132, 54140))

    inicio = time.perf_counter()
    seq = [consultar(pid) for pid in ids]
    print(f"En serie ({len(seq)} esperas): {time.perf_counter() - inicio:.2f} s")

    inicio = time.perf_counter()
    with ThreadPoolExecutor(max_workers=4) as pool:
        en_hilos = list(pool.map(consultar, ids))
    print(f"ThreadPool(4) ({len(en_hilos)} esperas): {time.perf_counter() - inicio:.2f} s")

    inicio = time.perf_counter()
    with ThreadPoolExecutor(max_workers=8) as pool:
        en_ocho = list(pool.map(consultar, ids))
    print(f"ThreadPool(8) ({len(en_ocho)} esperas): {time.perf_counter() - inicio:.2f} s")
