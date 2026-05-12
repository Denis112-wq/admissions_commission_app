from django.urls import path
from . import views

app_name = 'references'

urlpatterns = [
    path('faculties/', views.faculty_list, name='faculty_list'),
    path('faculties/create/', views.faculty_create, name='faculty_create'),
    path('faculties/<int:pk>/edit/', views.faculty_update, name='faculty_update'),
    path('specialties/', views.specialty_list, name='specialty_list'),
    path('specialties/create/', views.specialty_create, name='specialty_create'),
    path('specialties/<int:pk>/edit/', views.specialty_update, name='specialty_update'),
]
