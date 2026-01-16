from django.contrib.auth.forms import UserCreationForm
from django.forms import ModelForm
from accounts.models import User
from django import forms

class UserFormRegister(UserCreationForm):
    class Meta:
        model = User
        fields = ('full_name', 'matricula', 'password1', 'password2')
        labels = {
            'full_name':'Nome completo',
            'matricula':'Matrícula',
            'email':'Email'
        }
        widgets = {
            'full_name':forms.TextInput(attrs={'class': 'form-control'}),
            'matricula':forms.TextInput(attrs={'class': 'form-control'}),
            'email':forms.EmailInput(attrs={'class': 'form-control'}),
        }