import httpx2

with httpx2.Client(base_url="https://archive-api.open-meteo.com/v1", timeout=10) as cliente:
    for dia in ("2025-12-20", "2025-12-21", "2025-12-22"):
        respuesta = cliente.get(
            "/archive",
            params={
                "latitude": 42.65,
                "longitude": -0.03,
                "start_date": dia,
                "end_date": dia,
                "daily": "snowfall_sum",
                "timezone": "Europe/Madrid",
            },
        ).raise_for_status()
        print(dia, respuesta.json()["daily"]["snowfall_sum"][0], "cm")
