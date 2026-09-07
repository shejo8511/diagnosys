import pytest

from exam.forms import TypeExamForm
from exam.models import TypeExam
from patient.models import ExamSample, PatientExam
from patient.views import savePatientImg


pytestmark = [pytest.mark.characterization, pytest.mark.django_db]


def test_exam_type_form_normalizes_name_to_uppercase(domain_data):
    form = TypeExamForm(
        data={"name": "synthetic lowercase", "description": "Synthetic description"}
    )
    assert form.is_valid(), form.errors
    exam_type = form.save()
    assert exam_type.name == "SYNTHETIC LOWERCASE"


def test_exam_type_list_renders_enabled_type(client, domain_data):
    client.force_login(domain_data["user_a"])
    response = client.get("/exam/type_exam/list_type_exam/")
    assert response.status_code == 200
    assert domain_data["exam_type"] in list(response.context["listTypeExam"])


def test_exam_list_renders_current_enabled_exam_objects(client, domain_data):
    client.force_login(domain_data["user_a"])
    response = client.get("/exam/stream/listExams/")
    assert response.status_code == 200
    assert domain_data["exam_a"] in list(response.context["page"].object_list)


def test_own_exam_detail_contains_patient_and_samples(client, domain_data):
    client.force_login(domain_data["user_a"])
    response = client.get(f"/exam/stream/detailExams/{domain_data['exam_a'].pk}/")
    assert response.status_code == 200
    assert response.context["datailPatient"] == domain_data["patient_a"]
    assert list(response.context["detailExamsSample"]) == [domain_data["sample_a"]]


def test_video_stream_post_reuses_existing_exam(client, domain_data):
    client.force_login(domain_data["user_a"])
    response = client.post(
        "/exam/stream/videoStream/",
        {
            "identification": domain_data["patient_a"].identification,
            "birthday": "1990-01-01",
            "full_name": domain_data["patient_a"].full_name,
            "typeExam": domain_data["exam_type"].pk,
        },
    )
    assert response.status_code == 200
    assert response.context["idExam"] == domain_data["exam_a"].pk
    assert PatientExam.objects.filter(company=domain_data["company_a"]).count() == 1


def test_stream_exam_post_exposes_existing_samples(client, domain_data):
    client.force_login(domain_data["user_a"])
    response = client.post(
        "/exam/stream/streamExam/",
        {
            "identification": domain_data["patient_a"].identification,
            "birthday": "1990-01-01",
            "full_name": domain_data["patient_a"].full_name,
            "typeExam": domain_data["exam_type"].pk,
        },
    )
    assert response.status_code == 200
    assert list(response.context["existing_samples"]) == [domain_data["sample_a"]]


def test_save_patient_image_creates_coherent_sample_relation(domain_data):
    sample_id = savePatientImg(
        name="synthetic-new.jpg",
        patient=domain_data["patient_a"].pk,
        typeExam=domain_data["exam_type"].pk,
        patientExam=domain_data["exam_a"].pk,
        company=domain_data["company_a"].pk,
        url_folder_sample="/synthetic/new",
        sample_url="exams/usuarios/phase2_user_a/synthetic-new.jpg",
        user=domain_data["user_a"].pk,
    )
    sample = ExamSample.objects.get(pk=sample_id)
    assert (sample.patient, sample.patientexam, sample.company) == (
        domain_data["patient_a"],
        domain_data["exam_a"],
        domain_data["company_a"],
    )


def test_exam_and_sample_state_defaults_are_enabled_unselected(domain_data):
    assert domain_data["exam_a"].enabled is True
    assert domain_data["sample_a"].enabled is True
    assert domain_data["sample_a"].select is False
    assert TypeExam.objects.get(pk=domain_data["exam_type"].pk).enabled is True
