from fastapi import FastAPI, HTTPException
import requests

# ------------------------------------------
# MicroServiço que expoe a temperatura da região
# da filial da PizzaPizza 
# usando open-meteo (open api climática)
# Estamos usando FastAPI com Uvicorn para 
# expor o serviço.
# ------------------------------------------
app = FastAPI(title="API de Temperatura com Open-Meteo")

def get_temperature(lat: float, lon: float) -> float:
    """
    Chama a API Open-Meteo e devolve apenas a temperature_2m.
    """
    url = (
        "https://api.open-meteo.com/v1/forecast"
        f"?latitude={lat}&longitude={lon}&current=temperature_2m"
    )

    try:
        response = requests.get(url, timeout=10)
        response.raise_for_status()  # dispara erro se status != 200
    except requests.RequestException as e:
        # Erro de rede, timeout, etc
        raise HTTPException(status_code=502, detail=f"Erro ao acessar Open-Meteo: {e}")

    data = response.json()

    # Valida se o campo esperado existe
    if "current" not in data or "temperature_2m" not in data["current"]:
        raise HTTPException(
            status_code=500,
            detail="Resposta da Open-Meteo não contém 'current.temperature_2m'.",
        )

    return data["current"]["temperature_2m"]


@app.get("/temperatura")
def temperatura(lat: float, lon: float):
    """
    Endpoint REST:
    GET /temperatura?lat=-22.90&lon=-47.06

    Retorna JSON com a temperatura em °C.
    """
    temp = get_temperature(lat, lon)
    return {
        "latitude": lat,
        "longitude": lon,
        "unidade": "Celsius",
        "temperature_2m": temp,
    }

# OPCIONAL: endpoint que retorna só texto puro
@app.get("/temperatura_txt")
def temperatura_txt(lat: float, lon: float):
    """
    Endpoint que devolve apenas texto (plain text).
    GET /temperatura_txt?lat=-22.90&lon=-47.06
    """
    temp = get_temperature(lat, lon)
    return f"Temperatura em ({lat}, {lon}): {temp} °C"