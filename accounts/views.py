from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.models import Group
from .forms import RegistrationForm
from django.contrib.auth.decorators import login_required
from django.core.exceptions import PermissionDenied
from django.contrib.auth import get_user_model
from .forms import RegistrationForm, UserRoleForm
from django.shortcuts import get_object_or_404

User = get_user_model()

def register(request):
    if request.method == 'POST':
        form = RegistrationForm(request.POST)

        if form.is_valid():
            user = form.save()
            student_group = Group.objects.get(name='Student')
            user.groups.add(student_group)

            return redirect('accounts:login')

    else:
        form = RegistrationForm()

    return render(request, 'accounts/register.html', {'form': form})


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

    return render(request, 'accounts/login.html', {'error': error})


def user_logout(request):
    if request.method == 'POST':
        logout(request)

    return redirect('accounts:login')

@login_required
def manage_users(request):

    if not request.user.groups.filter(name='Admin').exists():
        raise PermissionDenied

    if request.method == 'POST':
        user_id = request.POST.get('user_id')
        selected_user = get_object_or_404(User, id=user_id)

        form = UserRoleForm(request.POST, user=selected_user)

        if form.is_valid():
            form.save(selected_user)
            return redirect('accounts:manage_users')

    users = User.objects.all().prefetch_related('groups')

    user_data = [
        {
            'user': user,
            'form': UserRoleForm(user=user)
        }
        for user in users
    ]

    return render(request, 'accounts/manage_users.html', {
        'user_data': user_data
    })
    
@login_required
def toggle_user_status(request, user_id):

    if not request.user.groups.filter(name='Admin').exists():
        raise PermissionDenied

    if request.method != 'POST':
        raise PermissionDenied

    selected_user = get_object_or_404(User, id=user_id)

    if selected_user == request.user:
        raise PermissionDenied

    selected_user.is_active = not selected_user.is_active
    selected_user.save()

    return redirect('accounts:manage_users')