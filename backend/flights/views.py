from rest_framework import generics
from flights.models import Vuelo
from flights.serializers import VuelosSerializer

# Create your views here.

class VueloListView(generics.ListAPIView):
    queryset = Vuelo.objects.all()
    serializer_class = VuelosSerializer
