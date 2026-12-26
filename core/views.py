
from django.shortcuts import render
from training_programs.models import TrainingProgram


def home(request):
    programs = TrainingProgram.objects.filter(
        is_active=True
    ).select_related('coach')[:3]

    return render(request, 'home.html', {
        'programs': programs
    })


def about(request):
    return render(request, 'about.html')


def contact(request):
    return render(request, 'contact.html')
