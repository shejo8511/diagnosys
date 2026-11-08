from django.urls import path

from .views import PatientDetailView, PatientListCreateView, PatientSearchView


urlpatterns = [
    path("patients/", PatientListCreateView.as_view(), name="list-create"),
    path("patients/search/", PatientSearchView.as_view(), name="search"),
    path("patients/<int:patient_id>/", PatientDetailView.as_view(), name="detail"),
]
