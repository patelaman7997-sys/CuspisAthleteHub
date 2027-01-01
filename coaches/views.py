
from django.shortcuts import render
from .models import Coach


def coach_list(request):
    coaches = Coach.objects.filter(
        is_approved=True
    ).select_related('user')

    return render(request, 'coaches.html', {
        'coaches': coaches
    })
