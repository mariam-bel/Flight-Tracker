import requests

from flights.models import Vuelo
from flights.opensky import obtener_token

def obtener_aviones(limite):
    aviones = []

    token = obtener_token()
    headers = {
        'Authorization': 'Bearer ' + token,
    }
    params = {
        'lamin': 36,
        'lamax': 44,
        'lomin': -10,
        'lomax': 4
    }

    response = requests.get("https://opensky-network.org/api/states/all", headers=headers, timeout=(3, 10), params=params)
    response.raise_for_status()
    response_json = response.json()
    estado = response_json.get("states") or []

    for state in estado:
        if state[5] is None or state[6] is None:
            continue
        callsign = (state[1] or "").strip()
        if not callsign:
            callsign = "No call-sign"

        vuelo = {
            'ID' : state[0],
            'Origin Country': state[2],
            'Call-sign': callsign,
            'Longitude': state[5],
            'Latitude': state[6],
            'Velocity': state[9],
            'Track': state[10],
        }

        aviones.append(vuelo)

        if len(aviones) == limite:
            break

    return aviones



def guardar_aviones(aviones):
    cont_created = 0
    for vuelo in aviones:
        _, created = Vuelo.objects.update_or_create(
            id = vuelo['ID'],
            defaults={
                'origin_country': vuelo['Origin Country'],
                'call_sign': vuelo['Call-sign'],
                'longitude': vuelo['Longitude'],
                'latitude': vuelo['Latitude'],
                'velocity': vuelo['Velocity'],
                'track': vuelo['Track'],
            }
        )
        if created:
            cont_created += 1
    cont_updated = len(aviones) - cont_created

    return cont_updated, cont_created


