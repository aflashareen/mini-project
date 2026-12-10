from django.urls import path
from . import views

app_name = 'accounts'

urlpatterns = [
    path('register/', views.register, name='register'),
    path('login/', views.user_login, name='login'),
    path('logout/', views.user_logout, name='logout'),
    path('manage_users/', views.manage_users, name='manage_users'),
    path('toggle-status/<int:user_id>/',views.toggle_user_status,name='toggle_user_status'),
]