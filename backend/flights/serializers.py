from rest_framework import serializers

from flights.models import Vuelo


class VuelosSerializer(serializers.ModelSerializer):
    class Meta:
        model = Vuelo
        fields = ('id', 'origin_country', 'call_sign', 'last_seen', 'longitude', 'latitude', 'velocity', 'track')
