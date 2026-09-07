from django.urls import path

from .views import CsrfBootstrapView, CurrentUserView, ManagedPasswordView, SessionView


urlpatterns = [
    path("auth/csrf/", CsrfBootstrapView.as_view(), name="csrf"),
    path("auth/session/", SessionView.as_view(), name="session"),
    path("users/current/", CurrentUserView.as_view(), name="current-user"),
    path(
        "users/<int:user_id>/password/",
        ManagedPasswordView.as_view(),
        name="managed-password",
    ),
]
