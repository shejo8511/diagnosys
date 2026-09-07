"""HTTP-independent write use cases for tenant account management."""

from pathlib import Path

from django.conf import settings
from django.contrib.auth import get_user_model
from django.core.exceptions import PermissionDenied
from django.db import transaction

from .authorization import companies_manageable_by, users_manageable_by
from .models import Company, Membership
from security_audit.catalog import AuditEventType, AuditResourceType
from security_audit.services import record_event


class DuplicateEmailError(ValueError):
    """A company-account registration attempted to reuse an email."""


class DuplicateIdentificationError(ValueError):
    """A company-account registration attempted to reuse an identification."""


COMPANY_EDIT_FIELDS = (
    "company_name",
    "name",
    "last_name",
    "identification",
    "identification_type",
    "phone",
    "address",
    "logo",
    "country",
    "province",
    "city",
    "enable_custom_signature",
    "custom_signature_text",
)
USER_EDIT_FIELDS = ("username", "email", "first_name", "last_name")


def _require_authenticated(actor):
    if not actor.is_authenticated:
        raise PermissionDenied("Authentication is required for this operation.")


@transaction.atomic
def register_company_account(
    *,
    actor,
    username,
    email,
    password,
    first_name,
    last_name,
    company_data,
    membership_id,
):
    """Create the linked User/Company graph and its current media directory."""
    _require_authenticated(actor)
    user_type = get_user_model()
    if user_type.objects.filter(email=email).exists():
        raise DuplicateEmailError(email)
    if Company.objects.filter(identification=company_data["identification"]).exists():
        raise DuplicateIdentificationError(company_data["identification"])

    membership = Membership.objects.get(pk=membership_id)
    user = user_type.objects.create_user(
        username=username,
        email=email,
        password=password,
        first_name=first_name,
        last_name=last_name,
    )
    company = Company.objects.create(
        **{field: company_data[field] for field in COMPANY_EDIT_FIELDS},
        membership=membership,
        user=user,
    )

    Path(settings.MEDIA_EXAM_USUARIOS_ROOT, username).mkdir(parents=True)
    return company


@transaction.atomic
def update_company_account(*, actor, company_id, company_data, user_data):
    """Atomically update an authorized Company and its linked Django User."""
    company = companies_manageable_by(actor).select_related("user").get(pk=company_id)
    if not users_manageable_by(actor).filter(pk=company.user_id).exists():
        raise PermissionDenied("The linked user is outside the actor's scope.")

    for field in COMPANY_EDIT_FIELDS:
        setattr(company, field, company_data[field])
    company.save()

    managed_user = company.user
    for field in USER_EDIT_FIELDS:
        setattr(managed_user, field, user_data[field])
    managed_user.save()
    return company


@transaction.atomic
def change_managed_user_password(*, actor, target_user_id, new_password):
    """Apply Django password hashing after rechecking management scope."""
    target_user = users_manageable_by(actor).get(pk=target_user_id)
    target_user.set_password(new_password)
    target_user.save()
    record_event(
        event_type=AuditEventType.PASSWORD_CHANGED,
        actor=actor,
        resource_type=AuditResourceType.USER,
        resource_id=target_user.pk,
    )
    return target_user
