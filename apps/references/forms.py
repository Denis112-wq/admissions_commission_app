from django import forms
from .models import Faculty, Specialty


class FacultyForm(forms.ModelForm):
    class Meta:
        model = Faculty
        fields = ['name', 'code', 'description', 'is_active']
        widgets = {
            'description': forms.Textarea(attrs={'rows': 3}),
        }


class SpecialtyForm(forms.ModelForm):
    class Meta:
        model = Specialty
        fields = [
            'faculty',
            'code',
            'name',
            'qualification',
            'study_form',
            'duration_years',
            'seats_budget',
            'seats_paid',
            'is_active',
        ]
