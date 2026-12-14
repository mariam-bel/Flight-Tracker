from django.urls import path

from flights.views import VueloListView
urlpatterns = [
    path('vuelos/', VueloListView.as_view(), name='vuelo-list'),
]