from django.contrib import admin
from .models import Faculty, Specialty


@admin.register(Faculty)
class FacultyAdmin(admin.ModelAdmin):
    list_display = ('code', 'name', 'is_active')
    list_filter = ('is_active',)
    search_fields = ('code', 'name')


@admin.register(Specialty)
class SpecialtyAdmin(admin.ModelAdmin):
    list_display = ('code', 'name', 'faculty', 'study_form', 'is_active')
    list_filter = ('faculty', 'study_form', 'is_active')
    search_fields = ('code', 'name', 'qualification')
