from rest_framework import viewsets, filters
from.models import Airport, Flight, TicketAlert
from.serializers import AirportSerializer, FlightSerializer, TicketAlertSerializer
from django.shortcuts import render



class AirportViewSet(viewsets.ModelViewSet):
    queryset = Airport.objects.all()
    serializer_class = AirportSerializer
    filter_backends = [filters.SearchFilter]
    search_fields = ['code',  'city',  'country']


class FlightViewSet(viewsets.ModelViewSet):
    queryset = Flight.objects.all()
    serializer_class = FlightSerializer
    filter_backends = [filters.SearchFilter]
    search_fields = ['from_airport__code',  'to_airport__code',  'airline']


class TicketAlertViewSet(viewsets.ModelViewSet):
    queryset = TicketAlert.objects.all()
    serializer_class = TicketAlertSerializer


    def get_queryset(self):
        queryset = TicketAlert.objects.all()
        email = self.request.query_params.get('email')
        if email is not None:
            queryset = queryset.filter(email=email)
        return queryset
    


def ticket_frontend(request):
    flights = Flight.objects.all()
    return render(request, 'tickets/index.html', {'flights': flights})