
from django.shortcuts import get_object_or_404, redirect, render
from django.contrib.auth.decorators import login_required, permission_required
from django.core.exceptions import PermissionDenied

from courses.models import Course
from .models import Enrollment


@login_required
def enroll_course(request, course_id):

    if request.method != 'POST':
        raise PermissionDenied

    if not request.user.groups.filter(name='Student').exists():
        raise PermissionDenied

    course = get_object_or_404(Course, id=course_id)

    Enrollment.objects.get_or_create(
        student=request.user,
        course=course
    )

    return redirect('courses:home')


@login_required
@permission_required(
    'courses.can_manage_enrollments',
    raise_exception=True
)
def manage_enrollments(request):
    enrollments = Enrollment.objects.select_related(
        'student', 'course'
    )

    return render(
        request,
        'enrollments/manage_enrollments.html',
        {'enrollments': enrollments}
    )
