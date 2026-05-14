from django.db import models


class Airport(models.Model):
    code = models.CharField(max_length=3, unique=True)
    name = models.CharField(max_length=100)
    city = models.CharField(max_length=100)
    country = models.CharField(max_length=100)


    def __str__(self):
        return f"{self.city}  ({self.code})"
    

class Flight(models.Model):
    flight_number = models.CharField(max_length=20)
    airline = models.CharField(max_length=100)
    from_airport = models.ForeignKey(Airport,  on_delete=models.CASCADE,  related_name='departures')
    to_airport = models.ForeignKey(Airport, on_delete=models.CASCADE,  related_name='arrivals')
    departure_time = models.DateTimeField()
    arrival_time = models.DateTimeField()
    current_price = models.DecimalField(max_digits=10, decimal_places=2)
    updated_at = models.DateTimeField(auto_now=True)


    def __str__(self):
        return f"{self.flight_number}  ({self.from_airport.code}) -> {self.to_airport.code})"


class TicketAlert(models.Model) :
    email = models.EmailField()
    from_airport = models.ForeignKey(Airport,  on_delete=models.CASCADE,  related_name='alert_departures')
    to_airport = models.ForeignKey(Airport,  on_delete=models.CASCADE,  related_name='alert_arrivals')
    target_price = models.DecimalField(max_digits=10,  decimal_places=2)
    is_active = models.BooleanField(default=False)


    def __str__(self):
        return f"Alert for {self.email} ({self.target_price} AZN)"
    

    