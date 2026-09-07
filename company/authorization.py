"""Minimal authorization scopes for Company-owned account management."""

from django.contrib.auth import get_user_model

from .models import Company


def companies_manageable_by(actor):
    """Companies the actor may manage without exposing foreign tenant IDs."""
    queryset = Company.objects.all()
    if not actor.is_authenticated:
        return queryset.none()
    if actor.is_superuser:
        return queryset
    return queryset.filter(user_id=actor.pk)


def users_manageable_by(actor):
    """Users the actor may password-manage under the current OneToOne model."""
    queryset = get_user_model().objects.all()
    if not actor.is_authenticated:
        return queryset.none()
    if actor.is_superuser:
        return queryset
    return queryset.filter(pk=actor.pk)
