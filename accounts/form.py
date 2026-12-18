from django import forms
from django.contrib.auth.forms import UserCreationForm
from .models import User


class SignUpForm(UserCreationForm):
    ROLE_CHOICES=[
        ('admin','Admin'),
        ('organizer','Organizer'),
        ('customer','Customer'),
    ]

    email=forms.EmailField()
    role=forms.CoiceField(choices=ROLE_CHOICES)
    class Meta:
        model=User
        fields=['username','email','role','password1','password2']

class SigninForm(forms.Form):
        username=forms.CharField(max_length=20)
        password=forms.CharField(widget=forms.PasswordInput)
        
    

    
