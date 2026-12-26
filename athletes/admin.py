
from django.contrib import admin
from .models import Athlete


@admin.register(Athlete)
class AthleteAdmin(admin.ModelAdmin):
    list_display = (
        'full_name',
        'user',
        'sport',
        'gender',
        'phone',
        'created_at',
    )

    search_fields = (
        'full_name',
        'user__username',
        'sport',
        'phone',
    )

    list_filter = ('gender', 'sport')
