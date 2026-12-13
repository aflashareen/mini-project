
from django.shortcuts import get_object_or_404, redirect, render
from django.contrib.auth.decorators import login_required, permission_required
from django.core.exceptions import PermissionDenied

from courses.models import Course
from .models import Enrollment


@login_required
def enroll_course(request, course_id):

    print("METHOD:", request.method)
    print("USER:", request.user.username)
    print("GROUPS:", list(request.user.groups.values_list('name', flat=True)))

    if request.method != 'POST':
        raise PermissionDenied("Request must be POST")

    if not request.user.groups.filter(name='Student').exists():
        raise PermissionDenied("User is not a Student")

    course = get_object_or_404(Course, id=course_id)

    Enrollment.objects.get_or_create(
        student=request.user,
        course=course
    )

    return redirect('dashboard:student_courses')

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
        {
        'enrollments': enrollments,
        'status_choices': Enrollment.Status.choices
        }
    )

@login_required
@permission_required(
    'courses.can_manage_enrollments',
    raise_exception=True
)
def update_enrollment_status(request, enrollment_id):

    if request.method != 'POST':
        raise PermissionDenied

    enrollment = get_object_or_404(Enrollment, id=enrollment_id)

    new_status = request.POST.get('status')

    if new_status not in Enrollment.Status.values:
        raise PermissionDenied("Invalid enrollment status")

    enrollment.status = new_status
    enrollment.save()

    return redirect('enrollments:manage_enrollments')
