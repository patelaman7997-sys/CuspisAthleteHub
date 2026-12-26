
from django.shortcuts import render, redirect
from django.contrib.auth import login, logout
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.contrib.auth.forms import AuthenticationForm
from django.views.decorators.http import require_POST

from .forms import RegisterForm
from .models import UserProfile


def register_view(request):

    if request.method == 'POST':
        form = RegisterForm(request.POST)

        if form.is_valid():
            user = form.save()

            UserProfile.objects.create(
                user=user,
                role=form.cleaned_data['role']
            )

            login(request, user)

            messages.success(
                request,
                "Your account has been created successfully!"
            )
            return redirect('dashboard')

    else:
        form = RegisterForm()

    return render(request, 'register.html', {'form': form})


def login_view(request):

    if request.method == 'POST':
        form = AuthenticationForm(request, data=request.POST)

        if form.is_valid():
            user = form.get_user()
            login(request, user)

            messages.success(
                request,
                "You are now logged in!"
            )
            return redirect('dashboard')

    else:
        form = AuthenticationForm()

    return render(request, 'login.html', {'form': form})


@require_POST
@login_required
def logout_view(request):

    logout(request)

    messages.success(
        request,
        "You have been logged out successfully."
    )

    return redirect('home')

@login_required
def dashboard_view(request):

        try:
            profile = request.user.profile
        except UserProfile.DoesNotExist:
            messages.error(request, "Your user profile was not found.")
            return redirect('home')

        if profile.role == 'athlete':
            return redirect('athlete_dashboard')

        elif profile.role == 'coach':
            return redirect('coach_dashboard')

        return redirect('home')


@login_required
def athlete_dashboard(request):
    try:
        profile = request.user.profile
    except UserProfile.DoesNotExist:
        messages.error(
            request,
            "Your user profile was not found. Please contact the administrator."
        )
        return redirect('home')

    if profile.role != 'athlete':
        return redirect('dashboard')

    return render(request, 'athlete_dashboard.html', {
        'profile': profile
    })


@login_required
def coach_dashboard(request):
    try:
        profile = request.user.profile
    except UserProfile.DoesNotExist:
        messages.error(
            request,
            "Your user profile was not found. Please contact the administrator."
        )
        return redirect('home')

    if profile.role != 'coach':
        return redirect('dashboard')

    return render(request, 'coach_dashboard.html', {
        'profile': profile
    })

