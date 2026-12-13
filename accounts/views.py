from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import authenticate, login, logout, get_user_model
from django.contrib.auth.models import Group
from django.contrib.auth.decorators import login_required
from django.core.exceptions import PermissionDenied
from django.views.decorators.cache import never_cache

from .forms import RegistrationForm, UserRoleForm


User = get_user_model()


def register(request):
    form = RegistrationForm(request.POST or None)

    if request.method == "POST" and form.is_valid():
        user = form.save()
        student_group = Group.objects.get(name="Student")
        user.groups.add(student_group)

        return redirect("accounts:login")

    return render(request, "accounts/register.html", {"form": form})

@never_cache
def user_login(request):
    if request.user.is_authenticated:
        return redirect("dashboard:home")

    error = None

    if request.method == "POST":
        user = authenticate(
            request,
            username=request.POST.get("username"),
            password=request.POST.get("password")
        )

        if user is not None:
            login(request, user)
            return redirect("dashboard:home")

        error = "Invalid username or password"

    return render(request, "accounts/login.html", {"error": error})

def user_logout(request):
    if request.method == "POST":
        logout(request)

    return redirect("accounts:login")


@login_required
def manage_users(request):
    if not request.user.groups.filter(name="Admin").exists():
        raise PermissionDenied

    selected_user = None
    role_form = None

    if request.method == "POST":
        selected_user = get_object_or_404(
            User, id=request.POST.get("user_id")
        )

        role_form = UserRoleForm(request.POST, user=selected_user)

        if role_form.is_valid():
            role_form.save(selected_user)
            return redirect("accounts:manage_users")

    users = User.objects.all().prefetch_related("groups")

    user_data = [
        {
            "user": user,
            "form": (
                role_form if user == selected_user
                else UserRoleForm(user=user)
            )
        }
        for user in users
    ]

    return render(request, "accounts/manage_users.html", {
        "user_data": user_data
    })


@login_required
def toggle_user_status(request, user_id):
    if not request.user.groups.filter(name="Admin").exists():
        raise PermissionDenied

    if request.method != "POST":
        raise PermissionDenied

    selected_user = get_object_or_404(User, id=user_id)

    if selected_user == request.user:
        raise PermissionDenied

    selected_user.is_active = not selected_user.is_active
    selected_user.save(update_fields=["is_active"])

    return redirect("accounts:manage_users")
