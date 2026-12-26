
from django.contrib import admin
from .models import AthleteSession


@admin.register(AthleteSession)
class AthleteSessionAdmin(admin.ModelAdmin):
    list_display = (
        'athlete',
        'coach',
        'training_program',
        'session_date',
        'start_time',
        'duration_minutes',
        'status',
    )

    search_fields = (
        'athlete__full_name',
        'coach__full_name',
        'training_program__title',
    )

    list_filter = ('status', 'session_date', 'coach')
    date_hierarchy = 'session_date'
