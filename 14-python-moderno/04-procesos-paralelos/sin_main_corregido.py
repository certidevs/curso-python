from concurrent.futures import ProcessPoolExecutor


def doble(n: int) -> int:
    return n * 2


if __name__ == "__main__":
    with ProcessPoolExecutor(max_workers=2) as pool:
        print(list(pool.map(doble, [1, 2, 3, 4])))
