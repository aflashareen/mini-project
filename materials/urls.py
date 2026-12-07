
from django.urls import path
from . import views

app_name = 'materials'

urlpatterns = [
    path('', views.materials_home, name='home'),
    path('create/', views.create_material, name='create'),
    path('update/<int:material_id>/', views.update_material, name='update'),
    path('delete/<int:material_id>/', views.delete_material, name='delete'),
]
