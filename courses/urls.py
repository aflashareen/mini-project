from django.urls import path
from . import views

app_name = "courses"

urlpatterns = [
    path("", views.course_list, name="home"),
    path("create/", views.create_course, name="create_course"),
    path("update/<int:course_id>/", views.update_course, name="update_course"),
    path("delete/<int:course_id>/", views.delete_course, name="delete_course"),
]
