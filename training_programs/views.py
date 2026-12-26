
from django.shortcuts import render
from .models import TrainingProgram


def training_program_list(request):
    programs = TrainingProgram.objects.filter(
        is_active=True
    ).select_related('coach')

    return render(request, 'training_programs.html', {
        'programs': programs
    })
