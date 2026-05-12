from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.db.models import Q
from django.shortcuts import get_object_or_404, redirect, render

from .forms import AchievementForm, ApplicantForm, ApplicationForm, DocumentSubmissionForm
from .models import Achievement, Applicant, Application, DocumentSubmission


@login_required
def applicant_list(request):
    q = request.GET.get('q', '').strip()
    applicants = Applicant.objects.all()
    if q:
        applicants = applicants.filter(
            Q(last_name__icontains=q)
            | Q(first_name__icontains=q)
            | Q(middle_name__icontains=q)
            | Q(phone__icontains=q)
            | Q(email__icontains=q)
        )
    return render(request, 'admissions/applicant_list.html', {'applicants': applicants, 'q': q})


@login_required
def applicant_create(request):
    form = ApplicantForm(request.POST or None)
    if form.is_valid():
        applicant = form.save()
        messages.success(request, 'Абитуриент добавлен.')
        return redirect(applicant.get_absolute_url())
    return render(request, 'admissions/applicant_form.html', {'form': form, 'title': 'Новый абитуриент'})


@login_required
def applicant_update(request, pk):
    applicant = get_object_or_404(Applicant, pk=pk)
    form = ApplicantForm(request.POST or None, instance=applicant)
    if form.is_valid():
        applicant = form.save()
        messages.success(request, 'Данные абитуриента обновлены.')
        return redirect(applicant.get_absolute_url())
    return render(request, 'admissions/applicant_form.html', {'form': form, 'title': 'Редактирование абитуриента'})


@login_required
def applicant_detail(request, pk):
    applicant = get_object_or_404(Applicant.objects.prefetch_related('applications__specialty'), pk=pk)
    return render(request, 'admissions/applicant_detail.html', {'applicant': applicant})


@login_required
def application_list(request):
    q = request.GET.get('q', '').strip()
    status = request.GET.get('status', '').strip()
    specialty_id = request.GET.get('specialty', '').strip()
    order = request.GET.get('order', '-submitted_at')
    allowed_ordering = {'-submitted_at', 'submitted_at', '-total_score', 'total_score', 'applicant__last_name'}

    applications = Application.objects.select_related('applicant', 'specialty', 'specialty__faculty')
    if q:
        applications = applications.filter(
            Q(applicant__last_name__icontains=q)
            | Q(applicant__first_name__icontains=q)
            | Q(applicant__middle_name__icontains=q)
            | Q(specialty__name__icontains=q)
            | Q(specialty__code__icontains=q)
        )
    if status:
        applications = applications.filter(status=status)
    if specialty_id:
        applications = applications.filter(specialty_id=specialty_id)
    if order in allowed_ordering:
        applications = applications.order_by(order)

    specialties = []
    from apps.references.models import Specialty
    specialties = Specialty.objects.all()

    context = {
        'applications': applications,
        'q': q,
        'status': status,
        'specialty_id': specialty_id,
        'order': order,
        'status_choices': Application.Status.choices,
        'specialties': specialties,
    }
    return render(request, 'admissions/application_list.html', context)


@login_required
def application_create(request):
    initial = {}
    applicant_id = request.GET.get('applicant')
    if applicant_id:
        initial['applicant'] = applicant_id
    form = ApplicationForm(request.POST or None, initial=initial)
    if form.is_valid():
        application = form.save()
        messages.success(request, 'Заявление зарегистрировано.')
        return redirect(application.get_absolute_url())
    return render(request, 'admissions/application_form.html', {'form': form, 'title': 'Новое заявление'})


@login_required
def application_update(request, pk):
    application = get_object_or_404(Application, pk=pk)
    form = ApplicationForm(request.POST or None, instance=application)
    if form.is_valid():
        application = form.save()
        messages.success(request, 'Заявление обновлено.')
        return redirect(application.get_absolute_url())
    return render(request, 'admissions/application_form.html', {'form': form, 'title': 'Редактирование заявления'})


@login_required
def application_detail(request, pk):
    application = get_object_or_404(
        Application.objects.select_related('applicant', 'specialty', 'specialty__faculty').prefetch_related('documents', 'achievements'),
        pk=pk,
    )
    return render(request, 'admissions/application_detail.html', {'application': application})


@login_required
def document_create(request, application_pk):
    application = get_object_or_404(Application, pk=application_pk)
    form = DocumentSubmissionForm(request.POST or None, initial={'application': application})
    if form.is_valid():
        form.save()
        messages.success(request, 'Документ сохранен.')
        return redirect(application.get_absolute_url())
    return render(request, 'admissions/document_form.html', {'form': form, 'title': 'Добавление документа', 'application': application})


@login_required
def document_update(request, pk):
    document = get_object_or_404(DocumentSubmission.objects.select_related('application'), pk=pk)
    form = DocumentSubmissionForm(request.POST or None, instance=document)
    if form.is_valid():
        document = form.save()
        messages.success(request, 'Документ обновлен.')
        return redirect(document.application.get_absolute_url())
    return render(request, 'admissions/document_form.html', {'form': form, 'title': 'Редактирование документа', 'application': document.application})


@login_required
def achievement_create(request, application_pk):
    application = get_object_or_404(Application, pk=application_pk)
    form = AchievementForm(request.POST or None, initial={'application': application})
    if form.is_valid():
        form.save()
        messages.success(request, 'Достижение сохранено.')
        return redirect(application.get_absolute_url())
    return render(request, 'admissions/achievement_form.html', {'form': form, 'title': 'Добавление достижения', 'application': application})


@login_required
def achievement_update(request, pk):
    achievement = get_object_or_404(Achievement.objects.select_related('application'), pk=pk)
    form = AchievementForm(request.POST or None, instance=achievement)
    if form.is_valid():
        achievement = form.save()
        messages.success(request, 'Достижение обновлено.')
        return redirect(achievement.application.get_absolute_url())
    return render(request, 'admissions/achievement_form.html', {'form': form, 'title': 'Редактирование достижения', 'application': achievement.application})


@login_required
def achievement_delete(request, pk):
    achievement = get_object_or_404(Achievement.objects.select_related('application'), pk=pk)
    application = achievement.application
    if request.method == 'POST':
        achievement.delete()
        messages.success(request, 'Достижение удалено.')
        return redirect(application.get_absolute_url())
    return render(request, 'admissions/achievement_confirm_delete.html', {'achievement': achievement, 'application': application})
