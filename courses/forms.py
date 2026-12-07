
from django import forms
from django.contrib.auth import get_user_model
from .models import Course

User = get_user_model()


class CourseForm(forms.ModelForm):

    class Meta:
        model = Course
        fields = ['title', 'description', 'instructor']

    def __init__(self, *args, user=None, **kwargs):
        super().__init__(*args, **kwargs)

        if user and user.groups.filter(name='Admin').exists():
            self.fields['instructor'].queryset = User.objects.filter(
                groups__name='Instructor'
            ).distinct()

        else:
            self.fields.pop('instructor', None)
