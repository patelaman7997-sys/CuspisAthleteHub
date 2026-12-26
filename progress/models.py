
from django.db import models
from athletes.models import Athlete
from sessions.models import AthleteSession


class ProgressRecord(models.Model):
    athlete = models.ForeignKey(
        Athlete,
        on_delete=models.CASCADE,
        related_name='progress_records'
    )
    session = models.ForeignKey(
        AthleteSession,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='progress_records'
    )
    recorded_date = models.DateField()
    weight = models.DecimalField(
        max_digits=5,
        decimal_places=2,
        null=True,
        blank=True
    )
    height = models.DecimalField(
        max_digits=5,
        decimal_places=2,
        null=True,
        blank=True
    )
    performance_notes = models.TextField(blank=True)
    achievements = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.athlete.full_name} - {self.recorded_date}"
