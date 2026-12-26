
from django.contrib import admin
from .models import Coach


@admin.register(Coach)
class CoachAdmin(admin.ModelAdmin):
    list_display = (
        'full_name',
        'user',
        'specialization',
        'experience_years',
        'phone',
        'created_at',
    )

    search_fields = (
        'full_name',
        'user__username',
        'specialization',
        'phone',
    )

    list_filter = ('specialization', 'experience_years')
