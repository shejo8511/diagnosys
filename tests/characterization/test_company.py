import pytest
from django.http import HttpResponse

from company.models import Company, Membership


pytestmark = [pytest.mark.characterization, pytest.mark.django_db]


def test_company_graph_matches_current_one_to_one_and_location_relations(domain_data):
    company = Company.objects.select_related(
        "user", "membership", "country", "province", "city"
    ).get(pk=domain_data["company_a"].pk)
    assert company.user == domain_data["user_a"]
    assert company.membership == domain_data["membership_a"]
    assert company.province.country == company.country
    assert company.city.province == company.province


def test_user_can_open_own_company_edit_form(client, domain_data):
    client.force_login(domain_data["user_a"])
    response = client.get(f"/company/company_edit/{domain_data['company_a'].pk}/")
    assert response.status_code == 200
    assert response.context["company"] == domain_data["company_a"]
    assert response.context["company_form"].instance == domain_data["company_a"]


def test_membership_list_builds_current_cost_ordered_context(client, domain_data, monkeypatch):
    captured = {}

    def capture_render(request, template, context):
        captured.update(context)
        return HttpResponse("synthetic membership rendering")

    monkeypatch.setattr("company.views.render", capture_render)
    client.force_login(domain_data["user_a"])
    response = client.get("/company/membership/list_membership/")
    assert response.status_code == 200
    assert list(captured["list_membership"]) == [
        domain_data["membership_a"],
        domain_data["membership_b"],
    ]


def test_location_ajax_endpoints_return_current_catalog_shape(client, domain_data):
    provinces = client.get(
        f"/company/ajax/provinces/{domain_data['country_a'].pk}/"
    )
    cities = client.get(
        f"/company/ajax/cities/{domain_data['province_a'].pk}/"
    )
    assert provinces.status_code == 200
    assert provinces.json() == [
        {"id": domain_data["province_a"].pk, "name": "PHASE2 PROVINCE A"}
    ]
    assert cities.json() == [
        {"id": domain_data["city_a"].pk, "name": "PHASE2 CITY A"}
    ]


def test_non_superuser_is_hidden_from_global_user_listing(client, domain_data):
    client.force_login(domain_data["user_a"])
    response = client.get("/company/listUsers/")
    assert response.status_code == 404


def test_membership_model_orders_by_cost(domain_data):
    assert list(Membership.objects.values_list("name", flat=True)) == [
        "PHASE2 PLAN A",
        "PHASE2 PLAN B",
    ]
