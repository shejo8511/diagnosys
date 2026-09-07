import pytest

from company.models import Company
from company.selectors import get_company_for_actor, manageable_companies
from exam.selectors import enabled_exams_for_actor, get_exam_for_actor, samples_for_exam
from patient.models import PatientExam
from patient.selectors import (
    find_patient_by_identification,
    patient_exams_for_actor,
)


pytestmark = pytest.mark.django_db


def test_company_selector_never_returns_foreign_tenant(domain_data):
    assert list(manageable_companies(domain_data["user_a"])) == [
        domain_data["company_a"]
    ]
    with pytest.raises(Company.DoesNotExist):
        get_company_for_actor(
            domain_data["user_a"], domain_data["company_b"].pk
        )


def test_patient_selectors_scope_search_and_exam_lists(domain_data):
    assert (
        find_patient_by_identification(
            domain_data["user_a"], domain_data["patient_b"].identification
        )
        is None
    )
    assert list(patient_exams_for_actor(domain_data["user_a"])) == [
        domain_data["exam_a"]
    ]


def test_exam_selectors_scope_exam_and_nested_samples(domain_data):
    with pytest.raises(PatientExam.DoesNotExist):
        get_exam_for_actor(domain_data["user_a"], domain_data["exam_b"].pk)
    assert list(
        samples_for_exam(domain_data["user_a"], domain_data["exam_a"])
    ) == [domain_data["sample_a"]]


def test_company_list_selector_hydrates_linked_user_without_n_plus_one(
    domain_data, django_assert_num_queries
):
    with django_assert_num_queries(1):
        companies = list(manageable_companies(domain_data["user_a"]))
        assert companies[0].user.username == domain_data["user_a"].username


def test_exam_and_sample_selectors_hydrate_key_relations_without_n_plus_one(
    domain_data, django_assert_num_queries
):
    with django_assert_num_queries(1):
        exams = list(enabled_exams_for_actor(domain_data["user_a"]))
        assert exams[0].patient.full_name == domain_data["patient_a"].full_name
        assert exams[0].company.company_name == domain_data["company_a"].company_name
        assert exams[0].type_exam.name == domain_data["exam_type"].name

    with django_assert_num_queries(1):
        samples = list(samples_for_exam(domain_data["user_a"], domain_data["exam_a"]))
        assert samples[0].patientexam.pk == domain_data["exam_a"].pk
        assert samples[0].patient.pk == domain_data["patient_a"].pk
        assert samples[0].company.pk == domain_data["company_a"].pk
