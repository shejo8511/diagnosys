import pytest
from django.urls import Resolver404, resolve, reverse

from exam.views import ReportExam01


pytestmark = [pytest.mark.security_baseline, pytest.mark.django_db]


@pytest.mark.parametrize("staff", [False, True])
def test_non_superuser_cannot_access_global_company_listing(
    client, domain_data, staff
):
    domain_data["user_a"].is_staff = staff
    domain_data["user_a"].save(update_fields=["is_staff"])
    client.force_login(domain_data["user_a"])
    response = client.get("/company/listUsers/")
    assert response.status_code == 404
    assert domain_data["company_b"].company_name.encode() not in response.content


def test_superuser_can_access_global_company_listing(
    client, domain_data, django_user_model
):
    platform_admin = django_user_model.objects.create_superuser(
        username="phase3c_list_admin",
        email="phase3c-list-admin@example.invalid",
        password="Phase3C-Only-Synthetic-Password!",
    )
    client.force_login(platform_admin)
    response = client.get("/company/listUsers/")
    assert response.status_code == 200
    assert domain_data["company_a"].company_name.encode() in response.content
    assert domain_data["company_b"].company_name.encode() in response.content


@pytest.mark.parametrize(
    "legacy_path",
    [
        "/exam/signin/",
        "/exam/api/login/",
        "/exam/register/",
        "/exam/home/",
        "/company/exams/list_exams/",
    ],
)
def test_legacy_duplicate_route_is_removed(legacy_path):
    with pytest.raises(Resolver404):
        resolve(legacy_path)


def test_report_route_is_not_shadowed_by_legacy_save_view():
    match = resolve("/exam/reports/reportExam01/")
    assert match.func.view_class is ReportExam01


def test_canonical_signin_reverse_uses_user_route():
    assert reverse("signin") == "/user/signin/"
