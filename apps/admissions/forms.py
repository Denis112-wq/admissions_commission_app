from django import forms
from .models import Achievement, Applicant, Application, DocumentSubmission


class DateInput(forms.DateInput):
    input_type = 'date'


class ApplicantForm(forms.ModelForm):
    class Meta:
        model = Applicant
        fields = [
            'last_name',
            'first_name',
            'middle_name',
            'birth_date',
            'phone',
            'email',
            'address',
            'passport_series',
            'passport_number',
            'education_institution',
            'education_year',
            'notes',
        ]
        widgets = {
            'birth_date': DateInput(),
            'notes': forms.Textarea(attrs={'rows': 3}),
        }


class ApplicationForm(forms.ModelForm):
    class Meta:
        model = Application
        fields = [
            'applicant',
            'specialty',
            'submitted_at',
            'study_basis',
            'gpa',
            'status',
            'recommendation_note',
        ]
        widgets = {
            'submitted_at': DateInput(),
            'recommendation_note': forms.Textarea(attrs={'rows': 3}),
        }


class DocumentSubmissionForm(forms.ModelForm):
    class Meta:
        model = DocumentSubmission
        fields = ['application', 'document_type', 'is_submitted', 'note']


class AchievementForm(forms.ModelForm):
    class Meta:
        model = Achievement
        fields = ['application', 'title', 'achievement_type', 'points', 'note']
