from django import forms
from django.forms import inlineformset_factory

from .models import LearningMaterial
from courses.models import Course


class LearningMaterialForm(forms.ModelForm):

    class Meta:
        model = LearningMaterial
        fields = [
            'course',
            'title',
            'material_type',
            'file',
            'external_url'
        ]

    def __init__(self, *args, user=None, **kwargs):
        super().__init__(*args, **kwargs)

        if user and user.groups.filter(name='Admin').exists():
            self.fields['course'].queryset = Course.objects.all()

        elif user and user.groups.filter(name='Instructor').exists():
            self.fields['course'].queryset = Course.objects.filter(
                instructor=user
            )

        else:
            self.fields['course'].queryset = Course.objects.none()


# Add this below the existing class

LearningMaterialFormSet = inlineformset_factory(
    Course,
    LearningMaterial,
    fields=['title', 'material_type', 'file', 'external_url'],
    extra=3,
    can_delete=True
)
