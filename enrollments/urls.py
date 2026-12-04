from django.urls import path
from . import views

app_name = 'enrollments'

urlpatterns = [
    path('', views.enrollments_home, name='home'),
]