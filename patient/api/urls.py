from django.urls import path

from .views import PatientDetailView, PatientListCreateView


urlpatterns = [
    path("patients/", PatientListCreateView.as_view(), name="list-create"),
    path("patients/<int:patient_id>/", PatientDetailView.as_view(), name="detail"),
]
