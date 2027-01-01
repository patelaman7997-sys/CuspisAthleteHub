
from django.shortcuts import render, get_object_or_404
from .models import TrainingProgram


def training_program_list(request):
    programs = TrainingProgram.objects.filter(
        is_active=True
    ).select_related('coach')

    return render(request, 'training_programs.html', {
        'programs': programs
    })


def training_program_detail(request, pk):
    program = get_object_or_404(
        TrainingProgram.objects.select_related('coach'),
        pk=pk,
        is_active=True
    )

    return render(request, 'program_detail.html', {
        'program': program
    })
