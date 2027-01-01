
from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('core.urls')),
    path('accounts/', include('accounts.urls')),
    path('programs/', include('training_programs.urls')),
    path('coaches/', include('coaches.urls')),
    path('fitness-classes/', include('workouts.urls')),
]

