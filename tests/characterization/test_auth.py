import pytest


pytestmark = [pytest.mark.characterization, pytest.mark.django_db]


def test_anonymous_home_redirects_to_signin(client):
    response = client.get("/")
    assert response.status_code == 302
    assert response.url == "user/signin/?next=/"


def test_signin_page_is_available_to_anonymous_user(client):
    response = client.get("/user/signin/")
    assert response.status_code == 200
    assert "form" in response.context


def test_valid_login_creates_authenticated_session(client, domain_data, synthetic_password):
    response = client.post(
        "/user/signin/",
        {"username": domain_data["user_a"].username, "password": synthetic_password},
    )
    assert response.status_code == 302
    assert client.session["_auth_user_id"] == str(domain_data["user_a"].pk)


def test_invalid_login_renders_current_error(client, domain_data):
    response = client.post(
        "/user/signin/",
        {"username": domain_data["user_a"].username, "password": "synthetic-wrong"},
    )
    assert response.status_code == 200
    assert "Usuario o Contraseña incorrectos" in response.content.decode()


def test_authenticated_user_is_redirected_away_from_signin(client, domain_data):
    client.force_login(domain_data["user_a"])
    response = client.get("/user/signin/")
    assert response.status_code == 302


def test_logout_requires_post_and_redirects_to_canonical_signin(client, domain_data):
    client.force_login(domain_data["user_a"])
    get_response = client.get("/user/signout/")
    assert get_response.status_code == 405
    assert client.session["_auth_user_id"] == str(domain_data["user_a"].pk)

    post_response = client.post("/user/signout/")
    assert post_response.status_code == 302
    assert post_response.url == "/user/signin/"
    assert "_auth_user_id" not in client.session


def test_api_login_valid_and_invalid_contract(client, domain_data, synthetic_password):
    valid = client.post(
        "/user/api/login/",
        {"username": domain_data["user_a"].username, "password": synthetic_password},
    )
    client.logout()
    invalid = client.post(
        "/user/api/login/",
        {"username": domain_data["user_a"].username, "password": "synthetic-wrong"},
    )
    assert valid.status_code == 200
    assert valid.json() == {"message": "Logged in successfully"}
    assert invalid.status_code == 400
    assert invalid.json() == {"message": "Invalid credentials"}


def test_protected_patient_page_redirects_anonymous_user(client):
    response = client.get("/patient/list_patients/")
    assert response.status_code == 302
    assert response.url == "user/signin/?next=/patient/list_patients/"
