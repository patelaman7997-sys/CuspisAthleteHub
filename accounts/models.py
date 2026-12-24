import profile

from django.core.checks import messages
from django.db import models
from django.contrib.auth.models import User
from django.http import request


class UserProfile(models.Model):

    ROLE_CHOICES = [
        ('athlete', 'Athlete'),
        ('coach', 'Coach'),
    ]

    user = models.OneToOneField(
        User,
        on_delete=models.CASCADE,
        related_name='profile'
    )

    role = models.CharField(
        max_length=20,
        choices=ROLE_CHOICES
    )

    phone = models.CharField(max_length=15, blank=True)

    profile_image = models.ImageField(
        upload_to='profiles/',
        blank=True,
        null=True
    )

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.user.username} - {self.role}"

  