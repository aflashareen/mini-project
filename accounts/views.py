from django.shortcuts import render, redirect
from .forms import RegistrationForm
from django.contrib.auth import authenticate, login
from django.contrib.auth import logout
from django.contrib.auth.models import Group
# Create your views here.


def register(request):

    if request.method == 'POST':

        form = RegistrationForm(request.POST)

        if form.is_valid():
            user = form.save()
            student_group = Group.objects.get(name = 'Student')
            user.groups.add(student_group)
            return redirect('accounts:login')

    else:
        form = RegistrationForm()

    return render(
        request,
        'accounts/register.html',
        {'form': form}
    )

def user_login(request):
    
    error = None

    if request.method == 'POST':

        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(
            request,
            username=username,
            password=password
        )

        if user is not None:

            login(request, user)

            return redirect('dashboard:home')
        
        error = 'Invalid username or password'

        
    return render(
        request,
        'accounts/login.html',
        {'error': error }
    )

    return render(request, 'accounts/login.html')

def user_logout(request):

    if request.method == 'POST':

        logout(request)

    return redirect('accounts:login')