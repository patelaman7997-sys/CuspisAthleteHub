
from django.contrib import admin
from .models import Coach


@admin.register(Coach)
class CoachAdmin(admin.ModelAdmin):
    list_display = (
        'full_name',
        'user',
        'specialization',
        'experience_years',
        'is_approved',
        'phone',
        'created_at',
    )

    list_editable = ('is_approved',)

    search_fields = (
        'full_name',
        'user__username',
        'specialization',
        'phone',
    )

    list_filter = (
        'specialization',
        'experience_years',
        'is_approved',
    )
