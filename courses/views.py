from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.core.exceptions import PermissionDenied
from .forms import CourseForm
from .models import Course
from django.shortcuts import get_object_or_404


@login_required
def create_course(request):

    if not request.user.groups.filter(name='Admin').exists():
        raise PermissionDenied

    if request.method == 'POST':
        form = CourseForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect('dashboard:admin_dashboard')

    else:
        form = CourseForm()

    return render(request, 'courses/create_course.html', {'form': form})

@login_required
def course_list(request):
    user = request.user

    if user.groups.filter(name='Admin').exists():
        courses = Course.objects.all()

    elif user.groups.filter(name='Instructor').exists():
        courses = Course.objects.filter(instructor=user)

    elif user.groups.filter(name='Student').exists():
        courses = Course.objects.all()

    else:
        raise PermissionDenied

    is_student = user.groups.filter(name='Student').exists()

    return render(request, 'courses/course_list.html', {
        'courses': courses,
        'is_student': is_student
    })
    
@login_required
def update_course(request, course_id):

    course = get_object_or_404(Course, id=course_id)

    is_admin = request.user.groups.filter(name='Admin').exists()
    is_instructor = request.user.groups.filter(name='Instructor').exists()

    if is_admin:
        pass

    elif is_instructor and course.instructor == request.user:
        pass

    else:
        raise PermissionDenied

    if request.method == 'POST':
        form = CourseForm(request.POST, instance=course)

        if form.is_valid():
            form.save()
            return redirect('courses:home')

    else:
        form = CourseForm(instance=course)

    return render(request, 'courses/update_course.html', {
        'form': form
    })

@login_required
def delete_course(request, course_id):

    course = get_object_or_404(Course, id=course_id)

    is_admin = request.user.groups.filter(name='Admin').exists()
    is_instructor = request.user.groups.filter(name='Instructor').exists()

    if is_admin:
        pass

    elif is_instructor and course.instructor == request.user:
        pass

    else:
        raise PermissionDenied

    if request.method == 'POST':
        course.delete()
        return redirect('courses:home')

    return render(request, 'courses/delete_course.html', {
        'course': course
    })