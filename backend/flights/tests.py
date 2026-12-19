from datetime import timedelta
from django.utils import timezone
from unittest.mock import patch
from django.test import TestCase
from .models import Vuelo
from django.urls import reverse
from .services import obtener_aviones, guardar_aviones

class VueloTestCase(TestCase):
    def setUp(self):
        Vuelo.objects.create(id="e48d22",  origin_country="Brazil", call_sign="PRMJM", longitude=-54.8969, latitude=54.8969, velocity=None, track=None)

    def test_create_vuelo(self):
        self.assertEqual(Vuelo.objects.count(), 1)

    def test_str_vuelo(self):
        vuelo = Vuelo.objects.get(id="e48d22")
        self.assertEqual(str(vuelo), "ID: e48d22, Call sign: PRMJM")

class GuardarAvionesTestCase(TestCase):
    def setUp(self):
        self.avion = {
            'ID': 'e48d22',
            'Origin Country': 'Brazil',
            'Call-sign': 'PRMJM',
            'Longitude': 54.8969,
            'Latitude': 54.8969,
            'Velocity': None,
            'Track': None,
        }

    def test_crea_vuelo_nuevo(self):
        actualizados, creados = guardar_aviones([self.avion])
        self.assertEqual(actualizados, 0)
        self.assertEqual(creados, 1)

        self.assertEqual(Vuelo.objects.count(), 1)

    def test_lista_vacia(self):
        actualizados, creados = guardar_aviones([])
        self.assertEqual(actualizados, 0)
        self.assertEqual(creados, 0)

        self.assertEqual(Vuelo.objects.count(), 0)

    def test_actualiza_vuelo_existente(self):
        guardar_aviones([self.avion])

        self.avion['Latitude'] = 10.0

        actualizados, creados = guardar_aviones([self.avion])

        self.assertEqual(actualizados, 1)
        self.assertEqual(creados, 0)
        self.assertEqual(Vuelo.objects.count(), 1)
        vuelo = Vuelo.objects.get(id=self.avion['ID'])
        self.assertEqual(vuelo.latitude, 10.0)

class VueloApiTestCase(TestCase):
    def setUp(self):
        self.url = reverse("vuelo-list")

    def test_conexion_url(self):
        respuesta = self.client.get(self.url)
        self.assertEqual(respuesta.status_code, 200)

    def test_lista_vacia(self):
        lista = self.client.get(self.url).json()
        self.assertEqual(lista, [])

    def test_comprueba_vuelo_existente(self):
        Vuelo.objects.create(id="e48d22",  origin_country="Brazil", call_sign="CODML", longitude=-54.8969, latitude=54.8969, velocity=235.5, track=30.4)
        datos = self.client.get(self.url).json()
        self.assertEqual(len(datos), 1)
        self.assertEqual(datos[0]['call_sign'], "CODML")
        self.assertEqual(datos[0]['velocity'], 235.5)
        self.assertEqual(datos[0]['track'], 30.4)

    def test_no_devuelve_vuelos_antiguos(self):
        Vuelo.objects.create(id="e48d22",  origin_country="Brazil", call_sign="PRMJM", longitude=-54.8969, latitude=54.8969, velocity=None, track=None)
        Vuelo.objects.filter(id="e48d22").update(last_seen = timezone.now() - timedelta(minutes=10))
        vuelos = self.client.get(self.url).json()

        self.assertEqual(len(vuelos), 0)


class ObtenerAvionesTestCase(TestCase):
    @patch("flights.services.requests.get")
    @patch("flights.services.obtener_token")
    def test_transformar_state(self, mock_token, mock_get):
        mock_token.return_value = "token-falso"
        mock_get.return_value.json.return_value = {
            "states": [
                ["e48d22", "PRMJM   ", "Brazil", None, None, -54.89, 10.5, None, None, 230.5, 45.0],
            ]
        }

        aviones = obtener_aviones(10)

        self.assertEqual(aviones, [{
            'ID': 'e48d22',
            'Origin Country': 'Brazil',
            'Call-sign': 'PRMJM',  # sin espacios
            'Longitude': -54.89,
            'Latitude': 10.5,
            'Velocity': 230.5,
            'Track': 45.0,
        }])

    @patch("flights.services.requests.get")
    @patch("flights.services.obtener_token")
    def test_vuelo_sin_posicion(self, mock_token, mock_get):
        mock_token.return_value = "token-falso"
        mock_get.return_value.json.return_value = {
            "states": [
                ["e48d22", "PRMJM   ", "Brazil", None, None, None, 10.5, None, None, None, None],
            ]
        }

        aviones = obtener_aviones(10)

        self.assertEqual(aviones, [])

    @patch("flights.services.requests.get")
    @patch("flights.services.obtener_token")
    def test_vuelo_sin_call_sign(self, mock_token, mock_get):
        mock_token.return_value = "token-falso"
        mock_get.return_value.json.return_value = {
            "states": [
                ["e48d22", None, "Brazil", None, None, -54.89, 10.5, None, None, None, None],
            ]
        }

        aviones = obtener_aviones(10)

        self.assertEqual(aviones[0]['Call-sign'], 'No call-sign')

    @patch("flights.services.requests.get")
    @patch("flights.services.obtener_token")
    def test_limite(self, mock_token, mock_get):
        mock_token.return_value = "token-falso"
        mock_get.return_value.json.return_value = {
            "states": [
                ["e48d22", 'PRMJM', "Brazil", None, None, -54.89, 10.5, None, None, None, None],
                ["e48d10", 'ASDPE', "Spain", None, None, 20.08, 34.987, None, None, None, None],
                ["e48d00", 'KMORT', "Portugal", None, None, 19.456, 15.895, None, None, None, None],
            ]
        }

        aviones = obtener_aviones(2)

        self.assertEqual(len(aviones), 2)

    @patch("flights.services.requests.get")
    @patch("flights.services.obtener_token")
    def test_state_vacio(self, mock_token, mock_get):
        mock_token.return_value = "token-falso"
        mock_get.return_value.json.return_value = {"states": None}

        aviones = obtener_aviones(10)

        self.assertEqual(aviones, [])
