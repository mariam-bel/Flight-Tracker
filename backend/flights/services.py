import time

import requests

from flights.models import Vuelo

def obtener_aviones(limite):
    try:
        aviones = []
        response = requests.get("https://opensky-network.org/api/states/all", timeout=(3, 10))
        response.raise_for_status()
        response_json = response.json()
        estado = response_json["states"]

        intentos = 0

        while intentos < 2:
            if estado is None:
                response = requests.get("https://opensky-network.org/api/states/all", timeout=(3, 10))
                response.raise_for_status()
                response_json = response.json()
                estado = response_json["states"]
            time.sleep(3000)
            intentos += 1

        if estado == "":
            print("No hay aviones en estos momentos.")
        else:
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
                }
                aviones.append(vuelo)

                if len(aviones) == limite:
                    break

        return aviones

    except requests.exceptions.ConnectionError:
        raise "Error: No se pudo conectar."
    except requests.exceptions.HTTPError as e:
        raise f"Error HTTP: {e.response.status_code}"
    except requests.exceptions.RequestException as req_err:
        raise f"An error occurred: {req_err}"


def guardar_aviones(aviones):
    contCreated = 0
    for vuelo in aviones:
        _, created = Vuelo.objects.update_or_create(
            id = vuelo['ID'],
            defaults={
                'origin_country': vuelo['Origin Country'],
                'call_sign': vuelo['Call-sign'],
                'longitude': vuelo['Longitude'],
                'latitude': vuelo['Latitude'],
            }
        )
        if created:
            contCreated += 1
    contUpdated = len(aviones) - contCreated

    return contUpdated, contCreated


