from datetime import date, datetime
from pathlib import Path
from zoneinfo import ZoneInfo

import pytest
from django.conf import settings

from company.models import City, Company, Country, Membership, Province
from exam.models import TypeExam
from patient.models import ExamSample, Patient, PatientExam


@pytest.fixture
def synthetic_password():
    return "Phase2-Only-Synthetic-Password!"


@pytest.fixture
def domain_data(db, django_user_model, synthetic_password):
    """Two coherent, synthetic tenant graphs for characterization/security."""
    user_a = django_user_model.objects.create_user(
        username="phase2_user_a",
        email="user-a@phase2.invalid",
        password=synthetic_password,
        first_name="Synthetic",
        last_name="Alpha",
    )
    user_b = django_user_model.objects.create_user(
        username="phase2_user_b",
        email="user-b@phase2.invalid",
        password=synthetic_password,
        first_name="Synthetic",
        last_name="Beta",
    )
    membership_a = Membership.objects.create(
        name="PHASE2 PLAN A", description="Synthetic test plan A", cost="10.00", connections=1
    )
    membership_b = Membership.objects.create(
        name="PHASE2 PLAN B", description="Synthetic test plan B", cost="20.00", connections=2
    )
    country_a = Country.objects.create(name="PHASE2 COUNTRY A")
    country_b = Country.objects.create(name="PHASE2 COUNTRY B")
    province_a = Province.objects.create(name="PHASE2 PROVINCE A", country=country_a)
    province_b = Province.objects.create(name="PHASE2 PROVINCE B", country=country_b)
    city_a = City.objects.create(name="PHASE2 CITY A", country=country_a, province=province_a)
    city_b = City.objects.create(name="PHASE2 CITY B", country=country_b, province=province_b)
    company_a = Company.objects.create(
        company_name="PHASE2 COMPANY A",
        name="Synthetic",
        last_name="Alpha",
        identification="P2COMPANYA001",
        identification_type="RUC",
        phone="0000000001",
        address="Synthetic address A",
        country=country_a,
        province=province_a,
        city=city_a,
        membership=membership_a,
        user=user_a,
    )
    company_b = Company.objects.create(
        company_name="PHASE2 COMPANY B",
        name="Synthetic",
        last_name="Beta",
        identification="P2COMPANYB001",
        identification_type="RUC",
        phone="0000000002",
        address="Synthetic address B",
        country=country_b,
        province=province_b,
        city=city_b,
        membership=membership_b,
        user=user_b,
    )
    exam_type = TypeExam.objects.create(
        name="PHASE2 SYNTHETIC EXAM", description="Synthetic examination type"
    )
    patient_a = Patient.objects.create(
        full_name="Synthetic Patient Alpha",
        identification="P2PAT0001",
        company=company_a,
        birthday=date(1990, 1, 1),
        age=36,
        create_by=user_a,
        update_by=user_a,
    )
    patient_b = Patient.objects.create(
        full_name="Synthetic Patient Beta",
        identification="P2PAT0002",
        company=company_b,
        birthday=date(1991, 2, 2),
        age=35,
        create_by=user_b,
        update_by=user_b,
    )
    local_today = datetime.now(ZoneInfo("America/Guayaquil")).date()
    exam_a = PatientExam.objects.create(
        patient=patient_a,
        type_exam=exam_type,
        company=company_a,
        date_exam=local_today,
        create_by=user_a,
        update_by=user_a,
    )
    exam_b = PatientExam.objects.create(
        patient=patient_b,
        type_exam=exam_type,
        company=company_b,
        date_exam=local_today,
        create_by=user_b,
        update_by=user_b,
    )
    sample_a = ExamSample.objects.create(
        name="synthetic-a.jpg",
        patient=patient_a,
        type_exam=exam_type,
        patientexam=exam_a,
        company=company_a,
        url_folder_sample="/synthetic/a",
        sample_url="exams/usuarios/phase2_user_a/synthetic-a.jpg",
        save_date=local_today,
        create_by=user_a,
        update_by=user_a,
    )
    sample_b = ExamSample.objects.create(
        name="synthetic-b.jpg",
        patient=patient_b,
        type_exam=exam_type,
        patientexam=exam_b,
        company=company_b,
        url_folder_sample="/synthetic/b",
        sample_url="exams/usuarios/phase2_user_b/synthetic-b.jpg",
        save_date=local_today,
        create_by=user_b,
        update_by=user_b,
    )
    for user in (user_a, user_b):
        Path(settings.MEDIA_EXAM_USUARIOS_ROOT, user.username).mkdir(parents=True, exist_ok=True)

    return {
        "user_a": user_a,
        "user_b": user_b,
        "company_a": company_a,
        "company_b": company_b,
        "membership_a": membership_a,
        "membership_b": membership_b,
        "country_a": country_a,
        "country_b": country_b,
        "province_a": province_a,
        "province_b": province_b,
        "city_a": city_a,
        "city_b": city_b,
        "patient_a": patient_a,
        "patient_b": patient_b,
        "exam_type": exam_type,
        "exam_a": exam_a,
        "exam_b": exam_b,
        "sample_a": sample_a,
        "sample_b": sample_b,
    }
