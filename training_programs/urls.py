
from django.urls import path
from . import views

urlpatterns = [
    path('', views.training_program_list, name='training_program_list'),
    path('<int:pk>/', views.training_program_detail, name='training_program_detail'),
]
