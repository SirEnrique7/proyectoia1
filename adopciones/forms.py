from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User
from .models import Animal


class RegisterForm(UserCreationForm):
    email = forms.EmailField(required=True)

    class Meta:
        model = User
        fields = ('username', 'email', 'password1', 'password2')


class AnimalForm(forms.ModelForm):
    class Meta:
        model = Animal
        fields = ['species', 'name', 'breed', 'location', 'age', 'size', 'health_conditions', 'care', 'image']
