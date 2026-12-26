
from django.contrib import admin
from .models import ProgressRecord


@admin.register(ProgressRecord)
class ProgressRecordAdmin(admin.ModelAdmin):
    list_display = (
        'athlete',
        'session',
        'recorded_date',
        'weight',
        'height',
        'created_at',
    )

    search_fields = (
        'athlete__full_name',
        'performance_notes',
        'achievements',
    )

    list_filter = ('recorded_date',)
    date_hierarchy = 'recorded_date'
