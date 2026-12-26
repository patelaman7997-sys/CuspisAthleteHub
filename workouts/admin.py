
from django.contrib import admin
from .models import Workout


@admin.register(Workout)
class WorkoutAdmin(admin.ModelAdmin):
    list_display = (
        'exercise_name',
        'training_program',
        'sets',
        'repetitions',
        'duration_minutes',
        'created_at',
    )

    search_fields = ('exercise_name', 'training_program__title')
    list_filter = ('training_program',)
