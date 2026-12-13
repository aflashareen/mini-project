from django.urls import path
from . import views


app_name = "enrollments"

urlpatterns = [
    path("enroll/<int:course_id>/", views.enroll_course, name="enroll_course"),
    path("manage/", views.manage_enrollments, name="manage_enrollments"),
    path("update-status/<int:enrollment_id>/", views.update_enrollment_status, name="update_status"),
]
