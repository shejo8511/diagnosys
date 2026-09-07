from pathlib import Path

import pytest

from company.models import Company
from company.services import (
    change_managed_user_password,
    register_company_account,
    update_company_account,
)


pytestmark = pytest.mark.django_db


def _company_data(company, **overrides):
    values = {
        "company_name": company.company_name,
        "name": company.name,
        "last_name": company.last_name,
        "identification": company.identification,
        "identification_type": company.identification_type,
        "phone": company.phone,
        "address": company.address,
        "logo": company.logo,
        "country": company.country,
        "province": company.province,
        "city": company.city,
        "enable_custom_signature": company.enable_custom_signature,
        "custom_signature_text": company.custom_signature_text,
    }
    values.update(overrides)
    return values


def _user_data(user, **overrides):
    values = {
        "username": user.username,
        "email": user.email,
        "first_name": user.first_name,
        "last_name": user.last_name,
    }
    values.update(overrides)
    return values


def test_password_service_hashes_authorized_self_change(domain_data):
    changed = change_managed_user_password(
        actor=domain_data["user_a"],
        target_user_id=domain_data["user_a"].pk,
        new_password="Phase6-Direct-Service-Password!",
    )
    changed.refresh_from_db()
    assert changed.check_password("Phase6-Direct-Service-Password!")
    assert changed.password != "Phase6-Direct-Service-Password!"


def test_password_service_denies_cross_tenant_target(
    domain_data, synthetic_password
):
    with pytest.raises(domain_data["user_b"].DoesNotExist):
        change_managed_user_password(
            actor=domain_data["user_a"],
            target_user_id=domain_data["user_b"].pk,
            new_password="Phase6-Must-Not-Persist!",
        )
    domain_data["user_b"].refresh_from_db()
    assert domain_data["user_b"].check_password(synthetic_password)


def test_company_update_service_writes_both_authorized_models(domain_data):
    updated = update_company_account(
        actor=domain_data["user_a"],
        company_id=domain_data["company_a"].pk,
        company_data=_company_data(
            domain_data["company_a"], company_name="PHASE6 SERVICE COMPANY"
        ),
        user_data=_user_data(
            domain_data["user_a"], email="phase6-service@phase6.invalid"
        ),
    )
    updated.refresh_from_db()
    updated.user.refresh_from_db()
    assert updated.company_name == "PHASE6 SERVICE COMPANY"
    assert updated.user.email == "phase6-service@phase6.invalid"


def test_company_update_service_denies_foreign_company(domain_data):
    original_name = domain_data["company_b"].company_name
    with pytest.raises(Company.DoesNotExist):
        update_company_account(
            actor=domain_data["user_a"],
            company_id=domain_data["company_b"].pk,
            company_data=_company_data(
                domain_data["company_b"], company_name="MUST NOT PERSIST"
            ),
            user_data=_user_data(domain_data["user_b"]),
        )
    domain_data["company_b"].refresh_from_db()
    assert domain_data["company_b"].company_name == original_name


def test_registration_service_creates_linked_graph_and_media_root(domain_data):
    company = register_company_account(
        actor=domain_data["user_a"],
        username="phase6_registered_user",
        email="registered@phase6.invalid",
        password="Phase6-Registered-Password!",
        first_name="Phase6",
        last_name="Registered",
        membership_id=domain_data["membership_a"].pk,
        company_data={
            "company_name": "PHASE6 REGISTERED COMPANY",
            "name": "Phase6",
            "last_name": "Registered",
            "identification": "P6COMPANY0001",
            "identification_type": "RUC",
            "phone": "0000000003",
            "address": "Synthetic Phase 6 address",
            "logo": None,
            "country": domain_data["country_a"],
            "province": domain_data["province_a"],
            "city": domain_data["city_a"],
            "enable_custom_signature": False,
            "custom_signature_text": "",
        },
    )
    assert company.user.check_password("Phase6-Registered-Password!")
    assert company.membership == domain_data["membership_a"]
    from django.conf import settings

    assert Path(settings.MEDIA_EXAM_USUARIOS_ROOT, company.user.username).is_dir()
