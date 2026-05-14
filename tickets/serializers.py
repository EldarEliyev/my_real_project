from rest_framework import serializers
from.models import Airport, Flight, TicketAlert


class AirportSerializer(serializers.ModelSerializer):
    class Meta:
        model = Airport 
        fields = '__all__'


class FlightSerializer(serializers.ModelSerializer):
    from_airport = AirportSerializer(read_only=True)
    to_airport = AirportSerializer(read_only=True)
    from_airport_id = serializers.PrimaryKeyRelatedField(
        queryset=Airport.objects.all(), source='from_airport', write_only=True
    )
    to_airport_id = serializers.PrimaryKeyRelatedField(
        queryset=Airport.objects.all(), source='to_airport', write_only=True
    )

    departure_time = serializers.DateTimeField(format="%Y-%m-%d   %H:%M")
    arrival_time = serializers.DateTimeField(format="%Y-%m-%d  %H:%M")

    class Meta:
        model = Flight
        fields = [
            'id',
            'flight_number',
            'airline',
            'from_airport',
            'to_airport',
            'from_airport_id',
            'to_airport_id',
            'departure_time',
            'arrival_time',
            'current_price',
            'updated_at',
        ]


class TicketAlertSerializer(serializers.ModelSerializer):
    class Meta:
        model = TicketAlert
        fields = '__all__'


    def validate_target_price(self, value):
        if value <= 0:
            raise serializers.ValidationError("Hedef qiymet 0-dan boyuk olmalidir!")
        
        return value 


