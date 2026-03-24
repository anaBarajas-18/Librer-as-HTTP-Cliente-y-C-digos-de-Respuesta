from django.urls import path
from . import views

urlpatterns = [
    path('', views.consulta_api, name='consulta_api'),
]