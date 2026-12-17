from django.core.management.base import BaseCommand
from flights.services import obtener_aviones, guardar_aviones
import time

class Command(BaseCommand):
    help = 'Actualiza vuelos'

    def add_arguments(self, parser):
        parser.add_argument('--limite', help='Limita los vuelos registrados', default=10, type=int)
        parser.add_argument('--cada', help='Cada cuanto se actualizarán los vuelos', type=int)

    def actualizar_vuelos(self, aviones):
        actualizados, creados = guardar_aviones(aviones)
        self.stdout.write(self.style.SUCCESS(f"Aviones creados: {creados}\nAviones actualizados: {actualizados}"))

    def handle(self, *args, **options):
        limite = options['limite']
        cada = options['cada']

        if cada is None:
            aviones = obtener_aviones(limite)
            self.actualizar_vuelos(aviones)
        else:
            while True:
                aviones = obtener_aviones(limite)
                self.actualizar_vuelos(aviones)
                time.sleep(cada)

