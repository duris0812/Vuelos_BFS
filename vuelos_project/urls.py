from django.urls import path
from vuelos_app import views

urlpatterns = [
    path('', views.buscar_vuelos, name='buscar_vuelos'),
    path('resultado/', views.resultado_vuelos, name='resultado_vuelos'),
]
