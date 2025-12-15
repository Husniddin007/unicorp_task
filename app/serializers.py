from rest_framework import routers,serializers,viewsets
from .models import Stadium,Booking


class StadiumSerializer(serializers.ModelSerializer):
    owner = serializers.ReadOnlyField(source='owner.username')

    class Meta:
        model = Stadium
        fields = ['id','name','address','description','capacity','owner']

class BookingSerializer(serializers.ModelSerializer):
    user = serializers.ReadOnlyField(source='user.username')
    stadium_name = serializers.ReadOnlyField(source='stadium.name')

    class Meta:
        model = Booking
        fields = ['id','stadium','stadium_name','user','start','end','note']

    def validate(self, data):
        start = data.get('start')
        end = data.get('end')

        if start >= end:
            raise serializers.ValidationError()
        stadium = data.get('stadium')
        overlapping = Booking.objects.filter(
            stadium = stadium,
            start__lt = end,
            end__gt = start
        )
        if overlapping.exists():
            raise serializers.ValidationError()
        return data
        