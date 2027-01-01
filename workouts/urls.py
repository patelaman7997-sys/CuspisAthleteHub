
from django.urls import path
from . import views

urlpatterns = [
    path('', views.fitness_classes, name='fitness_classes'),
]
