from django.urls import path
from . import views

urlpatterns = [
    path('register/', views.register_view, name='register'),
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),

    path('dashboard/', views.dashboard_view, name='dashboard'),

    path('athlete-dashboard/', views.athlete_dashboard, name='athlete_dashboard'),
    path('coach-dashboard/', views.coach_dashboard, name='coach_dashboard'),
]