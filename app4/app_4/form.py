from django import forms
from .models import student

class AddStudentForm(forms.ModelForm):
    class Meta:
        model = student
        fields = ("name", "age", "fname")
        widgets = {
            'name': forms.TextInput(attrs={'class': 'form-control'}),
            'age': forms.NumberInput(attrs={'class': 'form-control'}),
            'fname': forms.TextInput(attrs={'class': 'form-control'}),
        }