from django.shortcuts import render
from django.http import HttpResponse

# Create your views here.

def enrollments_home(request):
    return HttpResponse("Welcome to LearnHub Enrollments")