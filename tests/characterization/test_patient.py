from datetime import date

import pytest

from patient.models import Patient, PatientExam
from patient.views import calatorAge, createPatient, createPatientExam


pytestmark = [pytest.mark.characterization, pytest.mark.django_db]


def test_create_patient_builds_synthetic_patient_for_company(domain_data):
    patient_id = createPatient(
        "P2PAT0003",
        "Synthetic Patient Gamma",
        domain_data["company_a"].pk,
        "2000-03-04",
        domain_data["user_a"].pk,
    )
    patient = Patient.objects.get(pk=patient_id)
    assert patient.company == domain_data["company_a"]
    assert patient.identification == "P2PAT0003"
    assert patient.age == calatorAge("2000-03-04")


def test_create_patient_reuses_same_company_identification(domain_data):
    patient_id = createPatient(
        domain_data["patient_a"].identification,
        "Ignored current-name input",
        domain_data["company_a"].pk,
        "1990-01-01",
        domain_data["user_a"].pk,
    )
    assert patient_id == domain_data["patient_a"].pk
    assert Patient.objects.filter(company=domain_data["company_a"]).count() == 1


def test_create_exam_reuses_same_patient_type_company_and_day(domain_data):
    exam_id = createPatientExam(
        domain_data["patient_a"].pk,
        domain_data["exam_type"].pk,
        domain_data["company_a"].pk,
        domain_data["user_a"].pk,
    )
    assert exam_id == domain_data["exam_a"].pk
    assert PatientExam.objects.filter(company=domain_data["company_a"]).count() == 1


def test_patient_exam_list_is_scoped_to_authenticated_company(client, domain_data):
    client.force_login(domain_data["user_a"])
    response = client.get("/patient/list_patients/")
    exams = list(response.context["listPatientExam"])
    assert response.status_code == 200
    assert domain_data["exam_a"] in exams
    assert domain_data["exam_b"] not in exams


def test_patient_search_returns_own_company_patient(client, domain_data):
    client.force_login(domain_data["user_a"])
    response = client.get(
        "/patient/search_patient_ajax/",
        {"identification": domain_data["patient_a"].identification},
    )
    assert response.status_code == 200
    assert response.json() == {
        "success": True,
        "full_name": domain_data["patient_a"].full_name,
        "birthday": "1990-01-01",
    }


def test_patient_search_does_not_return_other_company_patient(client, domain_data):
    client.force_login(domain_data["user_a"])
    response = client.get(
        "/patient/search_patient_ajax/",
        {"identification": domain_data["patient_b"].identification},
    )
    assert response.json() == {"success": False}


def test_patient_and_exam_default_ordering_is_by_id(domain_data):
    assert list(Patient.objects.values_list("pk", flat=True)) == [
        domain_data["patient_a"].pk,
        domain_data["patient_b"].pk,
    ]
    assert list(PatientExam.objects.values_list("pk", flat=True)) == [
        domain_data["exam_a"].pk,
        domain_data["exam_b"].pk,
    ]
