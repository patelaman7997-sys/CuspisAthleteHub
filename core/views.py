
from django.shortcuts import render, redirect
from django.contrib import messages
from training_programs.models import TrainingProgram
from .forms import ContactMessageForm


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
    if request.method == 'POST':
        form = ContactMessageForm(request.POST)

        if form.is_valid():
            form.save()
            messages.success(
                request,
                'Your message has been submitted successfully!'
            )
            return redirect('contact')
    else:
        form = ContactMessageForm()

    return render(request, 'contact.html', {
        'form': form
    })
