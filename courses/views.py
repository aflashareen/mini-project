from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.core.exceptions import PermissionDenied
from .forms import CourseForm
from .models import Course
from django.shortcuts import get_object_or_404
from django.contrib.auth.decorators import login_required, permission_required

@login_required
@permission_required('courses.add_course', raise_exception=True)
def create_course(request):

    is_admin = request.user.groups.filter(name='Admin').exists()
    is_instructor = request.user.groups.filter(name='Instructor').exists()

    if not (is_admin or is_instructor):
        raise PermissionDenied

    if request.method == 'POST':
        form = CourseForm(request.POST, user=request.user)

        if form.is_valid():
            course = form.save(commit=False)

            if is_instructor and not is_admin:
                course.instructor = request.user

            course.save()

            return redirect('courses:home')

    else:
        form = CourseForm(user=request.user)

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

    enrolled_course_ids = []

    if is_student:
        enrolled_course_ids = user.student_enrollments.values_list(
            'course_id',
            flat=True
        )

    return render(request, 'courses/course_list.html', {
        'courses': courses,
        'is_student': is_student,
        'enrolled_course_ids': enrolled_course_ids
    })
    
@login_required
@permission_required('courses.change_course', raise_exception=True)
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
        form = CourseForm(
            request.POST,
            instance=course,
            user=request.user
        )

        if form.is_valid():
            form.save()
            return redirect('courses:home')

    else:
        form = CourseForm(
            instance=course,
            user=request.user
        )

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