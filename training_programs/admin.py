
from django.contrib import admin
from .models import TrainingProgram


@admin.register(TrainingProgram)
class TrainingProgramAdmin(admin.ModelAdmin):
    list_display = (
        'title',
        'coach',
        'sport',
        'duration_weeks',
        'difficulty_level',
        'is_active',
        'created_at',
    )

    search_fields = ('title', 'sport', 'coach__full_name')
    list_filter = ('difficulty_level', 'sport', 'is_active')
