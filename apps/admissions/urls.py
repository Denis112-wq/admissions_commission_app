from django.urls import path
from . import views

app_name = 'admissions'

urlpatterns = [
    path('applicants/', views.applicant_list, name='applicant_list'),
    path('applicants/create/', views.applicant_create, name='applicant_create'),
    path('applicants/<int:pk>/', views.applicant_detail, name='applicant_detail'),
    path('applicants/<int:pk>/edit/', views.applicant_update, name='applicant_update'),
    path('applications/', views.application_list, name='application_list'),
    path('applications/create/', views.application_create, name='application_create'),
    path('applications/<int:pk>/', views.application_detail, name='application_detail'),
    path('applications/<int:pk>/edit/', views.application_update, name='application_update'),
    path('applications/<int:application_pk>/documents/create/', views.document_create, name='document_create'),
    path('documents/<int:pk>/edit/', views.document_update, name='document_update'),
    path('applications/<int:application_pk>/achievements/create/', views.achievement_create, name='achievement_create'),
    path('achievements/<int:pk>/edit/', views.achievement_update, name='achievement_update'),
    path('achievements/<int:pk>/delete/', views.achievement_delete, name='achievement_delete'),
]
