from django.contrib.auth.decorators import login_required
from django.db.models import Count
from django.shortcuts import render

from apps.admissions.models import Application


@login_required
def report_index(request):
    by_specialty = (
        Application.objects.select_related('specialty')
        .values('specialty__code', 'specialty__name')
        .annotate(total=Count('id'))
        .order_by('specialty__code')
    )
    status_map = dict(Application.Status.choices)
    by_status = [
        {'status': status_map.get(row['status'], row['status']), 'total': row['total']}
        for row in Application.objects.values('status').annotate(total=Count('id')).order_by('status')
    ]
    recommended = Application.objects.select_related('applicant', 'specialty').filter(
        status=Application.Status.RECOMMENDED
    ).order_by('-total_score', 'applicant__last_name')
    return render(
        request,
        'reports/index.html',
        {
            'by_specialty': by_specialty,
            'by_status': by_status,
            'recommended': recommended,
        },
    )
