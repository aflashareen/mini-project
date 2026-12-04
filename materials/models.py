from django.db import models

# Create your models here.
class LearningMaterial(models.Model):

    class MaterialType(models.TextChoices):
        VIDEO = 'VIDEO', 'Video'
        PDF = 'PDF', 'PDF'
        DOCUMENT = 'DOCUMENT', 'Document'
        LINK = 'LINK', 'External Link'

    course = models.ForeignKey(
        'courses.Course',
        on_delete=models.CASCADE,
        related_name='learning_materials'
    )

    title = models.CharField(max_length=200)

    material_type = models.CharField(
        max_length=20,
        choices=MaterialType.choices
    )

    file = models.FileField(
        upload_to='learning_materials/',
        blank=True,
        null=True
    )

    external_url = models.URLField(
        blank=True,
        null=True
    )

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title