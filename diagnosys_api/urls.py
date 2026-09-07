"""Domain-owned URL composition for the sole API version."""

from django.urls import include, path


urlpatterns = [
    path("", include(("user.api.urls", "identity"), namespace="identity")),
    path("", include(("company.api.urls", "company"), namespace="company")),
    path("", include(("patient.api.urls", "patient"), namespace="patient")),
    path("", include(("exam.api.urls", "exam"), namespace="exam")),
]
