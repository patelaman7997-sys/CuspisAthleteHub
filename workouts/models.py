
from django.db import models
from training_programs.models import TrainingProgram


class Workout(models.Model):
    training_program = models.ForeignKey(
        TrainingProgram,
        on_delete=models.CASCADE,
        related_name='workouts'
    )
    exercise_name = models.CharField(max_length=150)
    sets = models.PositiveIntegerField(default=3)
    repetitions = models.PositiveIntegerField(default=10)
    duration_minutes = models.PositiveIntegerField(
        null=True,
        blank=True
    )
    instructions = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.exercise_name
