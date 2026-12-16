from django.test import TestCase
from .models import Vuelo

# Create your tests here.

class VueloTestCase(TestCase):
    def setUp(self):
        Vuelo.objects.create(id="e48d22",  origin_country="Brazil", call_sign="PRMJM", longitude=-54.8969, latitude=54.8969)

    def test_create_vuelo(self):
        self.assertEqual(Vuelo.objects.count(), 1)

    def test_str_vuelo(self):
        vuelo = Vuelo.objects.get(id="e48d22")
        self.assertEqual(str(vuelo), "ID: e48d22, Call sign: PRMJM")

