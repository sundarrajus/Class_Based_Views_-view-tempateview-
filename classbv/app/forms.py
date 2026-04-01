from django import forms
from app.models import *

class StudenForm(forms.ModelForm):
    class Meta:
        model=Student
        fields='__all__'