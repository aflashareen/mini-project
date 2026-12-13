
from django.urls import path
from . import views


app_name = "dashboard"

urlpatterns = [
    path("", views.home, name="home"),

    path("admin/", views.admin_dashboard, name="admin_dashboard"),

    path("instructor/", views.instructor_dashboard, name="instructor_dashboard"),
    path("instructor/courses/", views.instructor_courses, name="instructor_courses"),

    path("student/", views.student_dashboard, name="student_dashboard"),
    path("student/courses/", views.student_courses, name="student_courses"),
    path("student/my-courses/", views.my_enrolled_courses, name="my_enrolled_courses"),
]
