
from django.urls import path
from . import views

urlpatterns = [
    path('', views.coach_list, name='coach_list'),
]
