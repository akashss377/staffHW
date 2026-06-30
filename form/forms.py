from django import forms
from .models import Staff
class details(forms.ModelForm):
    class Meta:
        model = Staff
        fields = ['name','email']