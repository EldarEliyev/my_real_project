from django.urls import path, include
from rest_framework.routers import DefaultRouter
from.views import AirportViewSet, FlightViewSet,  TicketAlertViewSet, ticket_frontend


router = DefaultRouter()
router.register(r'airports',  AirportViewSet, basename='airport')
router.register(r'flights',  FlightViewSet,  basename='flight')
router.register(r'alerts',  TicketAlertViewSet,  basename='alert')


urlpatterns = [
    path('',  include(router.urls)),
    path('dashboard/', ticket_frontend, name='frontend'), 
]

