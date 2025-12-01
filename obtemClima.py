import requests
import sys

# ----------------------------------
# obtem a temperatura da localidade
# Estamos usando uma api aberta
# para a obtenção da temperatura 
# em certa localidade.
# que irá servir de referencia 
# para a fabrica de massas.
# ----------------------------------

# -------------------------
# Coordenadas da filial
# lat: latitude
# lon: longitude 
# -------------------------

def get_temperature(lat: float, lon: float) -> float:
    url = (
        "https://api.open-meteo.com/v1/forecast"
        f"?latitude={lat}&longitude={lon}&current=temperature_2m"
    )

    response = requests.get(url)
    data = response.json()

    # Extrai apenas a temperatura
    return data["current"]["temperature_2m"]

# Exemplo de uso:
# lat = -22.90
# lon = -47.06

# temp = get_temperature(lat, lon)
# print(f"Temperatura atual: {temp}°C")