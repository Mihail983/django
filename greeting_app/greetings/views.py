from django.shortcuts import render, redirect
from django.contrib import messages
from .forms import NameForm
from .models import UserProfile


def home(request):
    if request.method == 'POST':
        form = NameForm(request.POST)
        if form.is_valid():
            form.save()
            name = form.cleaned_data['name']
            messages.success(request, f'Привет, {name}!')
            return redirect('home')
    else:
        form = NameForm()

    return render(request, 'greetings/home.html', {'form': form})