from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User, Group


class RegistrationForm(UserCreationForm):
    email = forms.EmailField(required=True)

    class Meta:
        model = User
        fields = ['username', 'email', 'password1', 'password2']


class UserRoleForm(forms.Form):
    role = forms.ModelChoiceField(
        queryset=Group.objects.filter(
            name__in=['Admin', 'Instructor', 'Student']
        ),
        empty_label="Select Role"
    )

    def __init__(self, *args, user=None, **kwargs):
        super().__init__(*args, **kwargs)

        if user:
            current_role = user.groups.filter(
                name__in=['Admin', 'Instructor', 'Student']
            ).first()

            if current_role:
                self.fields['role'].initial = current_role

    def save(self, user):
        role = self.cleaned_data['role']

        user.groups.remove(
            *Group.objects.filter(
                name__in=['Admin', 'Instructor', 'Student']
            )
        )

        user.groups.add(role)
        return user