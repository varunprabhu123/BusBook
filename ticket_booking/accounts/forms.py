from django.contrib.auth.models import User
from django import forms
from django.contrib.auth.forms import AuthenticationForm

class register_form(forms.ModelForm):
    class meta:
        model=User
        field=['username','email','password']
    
