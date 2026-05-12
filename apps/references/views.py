from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.shortcuts import get_object_or_404, redirect, render

from .forms import FacultyForm, SpecialtyForm
from .models import Faculty, Specialty


@login_required
def faculty_list(request):
    faculties = Faculty.objects.all()
    return render(request, 'references/faculty_list.html', {'faculties': faculties})


@login_required
def faculty_create(request):
    form = FacultyForm(request.POST or None)
    if form.is_valid():
        form.save()
        messages.success(request, 'Подразделение сохранено.')
        return redirect('references:faculty_list')
    return render(request, 'references/faculty_form.html', {'form': form, 'title': 'Новое подразделение'})


@login_required
def faculty_update(request, pk):
    faculty = get_object_or_404(Faculty, pk=pk)
    form = FacultyForm(request.POST or None, instance=faculty)
    if form.is_valid():
        form.save()
        messages.success(request, 'Подразделение обновлено.')
        return redirect('references:faculty_list')
    return render(request, 'references/faculty_form.html', {'form': form, 'title': 'Редактирование подразделения'})


@login_required
def specialty_list(request):
    specialties = Specialty.objects.select_related('faculty').all()
    return render(request, 'references/specialty_list.html', {'specialties': specialties})


@login_required
def specialty_create(request):
    form = SpecialtyForm(request.POST or None)
    if form.is_valid():
        form.save()
        messages.success(request, 'Специальность сохранена.')
        return redirect('references:specialty_list')
    return render(request, 'references/specialty_form.html', {'form': form, 'title': 'Новая специальность'})


@login_required
def specialty_update(request, pk):
    specialty = get_object_or_404(Specialty, pk=pk)
    form = SpecialtyForm(request.POST or None, instance=specialty)
    if form.is_valid():
        form.save()
        messages.success(request, 'Специальность обновлена.')
        return redirect('references:specialty_list')
    return render(request, 'references/specialty_form.html', {'form': form, 'title': 'Редактирование специальности'})
