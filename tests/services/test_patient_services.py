import pytest

from company.models import Company
from patient.services import calculate_age, get_or_create_patient


pytestmark = pytest.mark.django_db


def test_patient_service_creates_and_reuses_company_identifier(domain_data):
    created = get_or_create_patient(
        actor=domain_data["user_a"],
        company_id=domain_data["company_a"].pk,
        identification="P6PAT0003",
        full_name="Phase6 Direct Patient",
        birthday="2000-03-04",
    )
    reused = get_or_create_patient(
        actor=domain_data["user_a"],
        company_id=domain_data["company_a"].pk,
        identification="P6PAT0003",
        full_name="Ignored on reuse",
        birthday="2001-01-01",
    )
    assert reused.pk == created.pk
    assert created.age == calculate_age("2000-03-04")


def test_patient_service_denies_foreign_company_before_write(domain_data):
    with pytest.raises(Company.DoesNotExist):
        get_or_create_patient(
            actor=domain_data["user_a"],
            company_id=domain_data["company_b"].pk,
            identification="P6DENIED01",
            full_name="Must Not Persist",
            birthday="2000-01-01",
        )
