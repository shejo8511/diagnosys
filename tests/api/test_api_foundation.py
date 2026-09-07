import pytest
from django.conf import settings

from tests.api.helpers import assert_error, json_request


pytestmark = pytest.mark.django_db


def test_drf_security_defaults_are_explicit():
    config = settings.REST_FRAMEWORK
    assert config["DEFAULT_AUTHENTICATION_CLASSES"] == (
        "rest_framework.authentication.SessionAuthentication",
    )
    assert config["DEFAULT_PERMISSION_CLASSES"] == (
        "rest_framework.permissions.IsAuthenticated",
    )
    assert config["DEFAULT_RENDERER_CLASSES"] == (
        "rest_framework.renderers.JSONRenderer",
    )
    assert config["DEFAULT_PARSER_CLASSES"] == (
        "rest_framework.parsers.JSONParser",
    )
    assert config["ALLOWED_VERSIONS"] == ("v1",)


@pytest.mark.parametrize(
    "path",
    [
        "/api/v1/company/current/",
        "/api/v1/users/current/",
        "/api/v1/patients/",
        "/api/v1/exams/",
        "/api/v1/exams/1/",
    ],
)
def test_anonymous_domain_api_is_denied_with_standard_error(client, path):
    assert_error(client.get(path), 403, "authentication_required")


def test_unsupported_method_uses_standard_405(domain_data, client):
    client.force_login(domain_data["user_a"])
    response = json_request(client, "post", "/api/v1/users/current/", {})
    assert_error(response, 405, "method_not_allowed")


def test_browsable_api_is_not_available(domain_data, client):
    client.force_login(domain_data["user_a"])
    response = client.get("/api/v1/users/current/", HTTP_ACCEPT="text/html")
    assert response.status_code == 406
    assert response["Content-Type"].startswith("application/json")


def test_unversioned_business_path_does_not_exist(client):
    assert client.get("/api/patients/").status_code == 404
