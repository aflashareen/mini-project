from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.core.exceptions import PermissionDenied
from courses.models import Course

@login_required
def home(request):
    user = request.user

    if user.groups.filter(name='Admin').exists():
        return redirect('dashboard:admin_dashboard')

    elif user.groups.filter(name='Instructor').exists():
        return redirect('dashboard:instructor_dashboard')

    elif user.groups.filter(name='Student').exists():
        return redirect('dashboard:student_dashboard')

    return render(request, 'dashboard/no_role.html')


@login_required
def admin_dashboard(request):
    if not request.user.groups.filter(name='Admin').exists():
        raise PermissionDenied

    return render(request, 'dashboard/admin.html')


@login_required
def instructor_dashboard(request):
    if not request.user.groups.filter(name='Instructor').exists():
        raise PermissionDenied

    return render(request, 'dashboard/instructor.html')


@login_required
def student_dashboard(request):
    if not request.user.groups.filter(name='Student').exists():
        raise PermissionDenied

    return render(request, 'dashboard/student.html')

from courses.models import Course

@login_required
def student_courses(request):
    if not request.user.groups.filter(name='Student').exists():
        raise PermissionDenied

    courses = Course.objects.all()

    return render(request, 'dashboard/student_courses.html', {
        'courses': courses
    })
@login_required
def instructor_courses(request):
    if not request.user.groups.filter(name='Instructor').exists():
        raise PermissionDenied

    courses = Course.objects.filter(instructor=request.user)

    return render(request, 'dashboard/instructor_courses.html', {
        'courses': courses
    })