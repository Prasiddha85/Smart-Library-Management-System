from rest_framework import serializers
from apps.circulation.models import Circulation, Reservation


class CirculationSerializer(serializers.ModelSerializer):
    class Meta:
        model = Circulation
        fields = '__all__'

class ReservationSerializer(serializers.ModelSerializer):
    class Meta:
        model = Reservation
        fields = '__all__'
        read_only_fields = ['id', 'member', 'reserved_at']