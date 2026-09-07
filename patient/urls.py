from django.urls import path
from patient import views

urlpatterns = [
    path('list_patients/', views.listPatientExam, name='list_patients'),
    path('search_patient_ajax/', views.search_patient_ajax, name='search_patient_ajax'),
]