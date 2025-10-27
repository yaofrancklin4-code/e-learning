from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User

class UserRegistrationForm(UserCreationForm):
    email = forms.EmailField(required=True)
    level = forms.ChoiceField(choices=[
        ('BEGINNER', 'Débutant'),
        ('INTERMEDIATE', 'Intermédiaire'),
        ('ADVANCED', 'Avancé')
    ])

    class Meta:
        model = User
        fields = ('username', 'email', 'password1', 'password2', 'level')