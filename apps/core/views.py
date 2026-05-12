from django.contrib.auth.decorators import login_required
from django.db.models import Count
from django.shortcuts import render

from apps.admissions.models import Applicant, Application
from apps.references.models import Faculty, Specialty


@login_required
def dashboard_view(request):
    status_map = dict(Application.Status.choices)
    applications_by_status = [
        {'status': status_map.get(row['status'], row['status']), 'total': row['total']}
        for row in Application.objects.values('status').annotate(total=Count('id')).order_by('status')
    ]
    top_applications = Application.objects.select_related('applicant', 'specialty').order_by('-total_score', '-submitted_at')[:10]
    context = {
        'applicant_count': Applicant.objects.count(),
        'application_count': Application.objects.count(),
        'faculty_count': Faculty.objects.count(),
        'specialty_count': Specialty.objects.count(),
        'recommended_count': Application.objects.filter(status=Application.Status.RECOMMENDED).count(),
        'applications_by_status': applications_by_status,
        'top_applications': top_applications,
    }
    return render(request, 'core/dashboard.html', context)
