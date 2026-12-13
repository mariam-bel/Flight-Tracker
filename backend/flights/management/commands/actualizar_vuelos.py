from django.core.management.base import BaseCommand
from flights.services import obtener_aviones, guardar_aviones

class Command(BaseCommand):
    help = 'Actualiza vuelos'

    def add_arguments(self, parser):
        parser.add_argument('--limite', help='Limita los vuelos registrados', default=10, type=int)

    def handle(self, *args, **options):
        limite = options['limite']
        aviones = obtener_aviones(limite)
        actualizados, creados = guardar_aviones(aviones)
        self.stdout.write(self.style.SUCCESS(f"Aviones creados: {creados}\nAviones actualizados: {actualizados}"))