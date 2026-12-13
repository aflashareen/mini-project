from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.core.exceptions import PermissionDenied
from courses.models import Course
from django.contrib.auth import get_user_model
from enrollments.models import Enrollment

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

    enrolled_courses = Course.objects.filter(
        students=request.user
    ).select_related('instructor')

    return render(request, 'dashboard/student.html', {
        'enrolled_courses': enrolled_courses
    })


@login_required
def student_courses(request):
    if not request.user.groups.filter(name='Student').exists():
        raise PermissionDenied

    courses = Course.objects.all()

    enrolled_course_ids = Enrollment.objects.filter(
        student=request.user
    ).values_list('course_id', flat=True)

    return render(request, 'dashboard/student_courses.html', {
        'courses': courses,
        'enrolled_course_ids': enrolled_course_ids,
    })
    
@login_required
def instructor_courses(request):
    if not request.user.groups.filter(name='Instructor').exists():
        raise PermissionDenied

    courses = Course.objects.filter(instructor=request.user)

    return render(request, 'dashboard/instructor_courses.html', {
        'courses': courses
    })
    
@login_required
def my_enrolled_courses(request):
    if not request.user.groups.filter(name='Student').exists():
        raise PermissionDenied

    courses = Course.objects.filter(
        students=request.user
    )

    return render(request, 'dashboard/my_enrolled_courses.html', {
        'courses': courses
    })

@login_required
def admin_dashboard(request):
    if not request.user.groups.filter(name='Admin').exists():
        raise PermissionDenied

    User = get_user_model()

    total_courses = Course.objects.count()
    total_users = User.objects.count()
    total_enrollments = Enrollment.objects.count()

    return render(request, 'dashboard/admin.html', {
        'total_courses': total_courses,
        'total_users': total_users,
        'total_enrollments': total_enrollments,
    })