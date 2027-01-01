
from django.shortcuts import render
from .models import Workout


def fitness_classes(request):
    workouts = Workout.objects.select_related(
        'training_program'
    ).filter(
        training_program__is_active=True
    )

    return render(request, 'fitness_classes.html', {
        'workouts': workouts
    })
