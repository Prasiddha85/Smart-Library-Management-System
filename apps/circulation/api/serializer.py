from rest_framework import serializers
from apps.circulation.models import Circulation, Reservation


class CirculationSerializer(serializers.ModelSerializer):
    class Meta:
        model = Circulation
        fields = '__all__'
        read_only_fields = ['id','issued_by','returned_at','status','renewal_count','created_at','updated_at','issued_at']

class ReservationSerializer(serializers.ModelSerializer):
    class Meta:
        model = Reservation
        fields = '__all__'
        read_only_fields = ['id', 'member', 'reserved_at']