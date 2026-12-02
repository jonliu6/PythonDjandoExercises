from django import forms
from .models import Participant

# class RegistrationForm(forms.ModelForm):
#     class Meta:
#         model = Participant
#         fields = ['name', 'email']

class RegistrationForm(forms.Form):
    name = forms.CharField(max_length=100)
    email = forms.EmailField(label='Email Address', max_length=100, widget=forms.EmailInput(attrs={'placeholder': 'Enter your email'}))