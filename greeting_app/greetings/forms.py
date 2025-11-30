from django import forms
from .models import UserProfile

class NameForm(forms.ModelForm):
    class Meta:
        model = UserProfile
        fields = ['name']
        labels = {
            'name': 'Введите ваше имя'
        }