from django.db import models
from django.conf import settings

# Create your models here.

class Enrollment(models.Model):
    class Status(models.TextChoices):
        ACTIVE = 'ACTIVE','Active'
        COMPLETED = 'COMPLETED','Completed'
        CANCELLED = 'CANCELLED','Cancelled'
        
    student = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='student_enrollments'
    )
    course = models.ForeignKey(
        'courses.Course',
        on_delete=models.CASCADE,
        related_name='course_enrollments'
    )
    enrolled_at = models.DateTimeField(auto_now_add=True)
    
    status = models.CharField(
        max_length=20,
        choices=Status.choices,
        default=Status.ACTIVE
    )
    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=['student', 'course'],
                name='unique_student_course'
            )
        ]

    def __str__(self):
        return f"{self.student.username} - {self.course.title}"