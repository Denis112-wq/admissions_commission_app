from django.contrib import admin
from .models import Achievement, Applicant, Application, DocumentSubmission


class DocumentInline(admin.TabularInline):
    model = DocumentSubmission
    extra = 0


class AchievementInline(admin.TabularInline):
    model = Achievement
    extra = 0


@admin.register(Applicant)
class ApplicantAdmin(admin.ModelAdmin):
    list_display = ('full_name', 'phone', 'email', 'education_institution')
    search_fields = ('last_name', 'first_name', 'middle_name', 'phone', 'email')


@admin.register(Application)
class ApplicationAdmin(admin.ModelAdmin):
    list_display = ('id', 'applicant', 'specialty', 'status', 'gpa', 'total_score', 'submitted_at')
    list_filter = ('status', 'study_basis', 'specialty__faculty', 'specialty')
    search_fields = ('applicant__last_name', 'applicant__first_name', 'specialty__name', 'specialty__code')
    inlines = [DocumentInline, AchievementInline]


@admin.register(DocumentSubmission)
class DocumentSubmissionAdmin(admin.ModelAdmin):
    list_display = ('application', 'document_type', 'is_submitted')
    list_filter = ('document_type', 'is_submitted')


@admin.register(Achievement)
class AchievementAdmin(admin.ModelAdmin):
    list_display = ('title', 'application', 'achievement_type', 'points')
    list_filter = ('achievement_type',)
    search_fields = ('title', 'application__applicant__last_name')
