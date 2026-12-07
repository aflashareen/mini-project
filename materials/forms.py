
from django import forms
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
