from django.db import models
from django.conf import settings
# Create your models here.

class Course(models.Model):
    students = models.ManyToManyField(
        settings.AUTH_USER_MODEL,
        through= 'enrollments.Enrollment',
        related_name='enrolled_courses',
        blank=True
    )
    title = models.CharField(max_length = 200)
    description = models.TextField()
    instructor = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        null = True,
        blank= True,
        related_name='courses'
    )
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now = True)
    
    def __str__(self):
        return self.title    
