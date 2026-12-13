from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required, permission_required
from django.core.exceptions import PermissionDenied
from django.core.paginator import Paginator
from django.contrib import messages
from django.db import transaction

from .models import Course
from .forms import CourseForm
from materials.forms import LearningMaterialFormSet


@login_required
@permission_required("courses.add_course", raise_exception=True)
def create_course(request):
    user = request.user

    is_admin = user.groups.filter(name="Admin").exists()
    is_instructor = user.groups.filter(name="Instructor").exists()

    if not (is_admin or is_instructor):
        raise PermissionDenied

    if request.method == "POST":
        form = CourseForm(request.POST, user=user)
        formset = LearningMaterialFormSet(request.POST, request.FILES)

        if form.is_valid() and formset.is_valid():
            with transaction.atomic():
                course = form.save(commit=False)

                if is_instructor and not is_admin:
                    course.instructor = user

                course.save()

                formset.instance = course
                formset.save()

            messages.success(request, "Course created successfully!")
            return redirect("dashboard:instructor_courses")

        messages.error(request, "Please correct the form errors.")

    else:
        form = CourseForm(user=user)
        formset = LearningMaterialFormSet()

    return render(request, "courses/create_course.html", {
        "form": form,
        "formset": formset
    })


@login_required
def course_list(request):
    user = request.user

    is_admin = user.groups.filter(name="Admin").exists()
    is_instructor = user.groups.filter(name="Instructor").exists()
    is_student = user.groups.filter(name="Student").exists()

    if is_admin or is_student:
        courses = Course.objects.all()

    elif is_instructor:
        courses = Course.objects.filter(instructor=user)

    else:
        raise PermissionDenied

    courses = courses.select_related("instructor")

    paginator = Paginator(courses, 5)
    courses = paginator.get_page(request.GET.get("page"))

    enrolled_course_ids = set()

    if is_student:
        enrolled_course_ids = set(
            user.student_enrollments.values_list("course_id", flat=True)
        )

    return render(request, "courses/course_list.html", {
        "courses": courses,
        "is_student": is_student,
        "is_admin": is_admin,
        "enrolled_course_ids": enrolled_course_ids
    })


@login_required
@permission_required("courses.change_course", raise_exception=True)
def update_course(request, course_id):
    course = get_object_or_404(Course, id=course_id)
    user = request.user

    is_admin = user.groups.filter(name="Admin").exists()
    is_instructor = user.groups.filter(name="Instructor").exists()
#ownership check
    if not (is_admin or (is_instructor and course.instructor == user)):
        raise PermissionDenied
#update existing course(instance)
    if request.method == "POST":
        form = CourseForm(request.POST, instance=course, user=user)
        formset = LearningMaterialFormSet(
            request.POST, request.FILES, instance=course
        )

        if form.is_valid() and formset.is_valid():
            with transaction.atomic():
                form.save()
                formset.save()

            messages.success(request, "Course updated successfully!")
            return redirect("courses:home")

        messages.error(request, "Please correct the form errors.")

    else:
        form = CourseForm(instance=course, user=user)
        formset = LearningMaterialFormSet(instance=course)

    return render(request, "courses/update_course.html", {
        "form": form,
        "formset": formset,
        "course": course
    })


@login_required
@permission_required("courses.delete_course", raise_exception=True)
def delete_course(request, course_id):
    course = get_object_or_404(Course, id=course_id)
    user = request.user

    is_admin = user.groups.filter(name="Admin").exists()
    is_instructor = user.groups.filter(name="Instructor").exists()

    if not (is_admin or (is_instructor and course.instructor == user)):
        raise PermissionDenied

    if request.method == "POST":
        course.delete()
        messages.success(request, "Course deleted successfully!")
        return redirect("dashboard:instructor_courses")

    return render(request, "courses/delete_course.html", {
        "course": course
    })
