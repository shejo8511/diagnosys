from django.urls import path

from .views import CurrentCompanyView


urlpatterns = [
    path("company/current/", CurrentCompanyView.as_view(), name="current"),
]
