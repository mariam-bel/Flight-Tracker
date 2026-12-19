from datetime import timedelta
from rest_framework import generics
from flights.models import Vuelo
from flights.serializers import VuelosSerializer
from django.utils import timezone

# Create your views here.

class VueloListView(generics.ListAPIView):
    serializer_class = VuelosSerializer

    def get_queryset(self):
        return Vuelo.objects.filter(last_seen__gte=(timezone.now() - timedelta(minutes=5)))