import httpx2

respuesta = httpx2.get(
    "https://archive-api.open-meteo.com/v1/archive",
    params={
        "latitude": 42.65,
        "longitude": -0.03,
        "start_date": "2025-12-21",
        "end_date": "2025-12-21",
        "daily": "nieve",
    },
    timeout=10,
)
print(respuesta.status_code, respuesta.json())
respuesta.raise_for_status()
