from asgiref.sync import async_to_sync
from channels.testing import WebsocketCommunicator
import pytest
from django.conf import settings

from exam.consumers import VideoConsumer
from exam_core.asgi import application


pytestmark = [
    pytest.mark.security_baseline,
    pytest.mark.websocket,
    pytest.mark.integration,
    pytest.mark.django_db(transaction=True),
]


def test_anonymous_websocket_connection_is_denied():
    async def scenario():
        communicator = WebsocketCommunicator(
            application,
            "/ws/exam/stream/videoStream/privatephase2/",
            headers=[(b"origin", b"http://testserver")],
        )
        connected, _ = await communicator.connect()
        if connected:
            await communicator.disconnect()
        assert connected is False

    async_to_sync(scenario)()


def test_other_company_user_cannot_join_and_receive_private_room(domain_data):
    async def scenario():
        first = WebsocketCommunicator(VideoConsumer.as_asgi(), "/")
        second = WebsocketCommunicator(VideoConsumer.as_asgi(), "/")
        room_name = domain_data["user_a"].username
        first.scope["url_route"] = {"kwargs": {"v_name": room_name}}
        second.scope["url_route"] = {"kwargs": {"v_name": room_name}}
        first.scope["user"] = domain_data["user_a"]
        second.scope["user"] = domain_data["user_b"]
        first_connected, _ = await first.connect()
        second_connected, _ = await second.connect()
        received = None
        if first_connected and second_connected:
            await first.send_to(text_data="synthetic-private-frame")
            await first.receive_json_from()
            received = await second.receive_json_from()
        if first_connected:
            await first.disconnect()
        if second_connected:
            await second.disconnect()
        assert second_connected is False
        assert received is None

    async_to_sync(scenario)()


def _authenticated_headers(client, user, origin=b"http://testserver"):
    client.force_login(user)
    session_cookie = client.cookies[settings.SESSION_COOKIE_NAME].value
    return [
        (
            b"cookie",
            f"{settings.SESSION_COOKIE_NAME}={session_cookie}".encode("ascii"),
        ),
        (b"origin", origin),
    ]


def test_websocket_rejects_untrusted_origin(client, domain_data):
    headers = _authenticated_headers(
        client,
        domain_data["user_a"],
        origin=b"https://untrusted.phase2.invalid",
    )

    async def scenario():
        communicator = WebsocketCommunicator(
            application,
            f"/ws/exam/stream/videoStream/{domain_data['user_a'].username}/",
            headers=headers,
        )
        connected, _ = await communicator.connect()
        if connected:
            await communicator.disconnect()
        assert connected is False

    async_to_sync(scenario)()


def test_company_owner_can_join_and_exchange_messages(client, domain_data):
    headers = _authenticated_headers(client, domain_data["user_a"])

    async def scenario():
        communicator = WebsocketCommunicator(
            application,
            f"/ws/exam/stream/videoStream/{domain_data['user_a'].username}/",
            headers=headers,
        )
        connected, _ = await communicator.connect()
        assert connected is True
        await communicator.send_to(text_data="synthetic-authorized-frame")
        assert await communicator.receive_json_from() == {
            "message": "synthetic-authorized-frame"
        }
        await communicator.disconnect()

    async_to_sync(scenario)()


def test_superuser_can_join_existing_company_room(client, domain_data, django_user_model):
    platform_admin = django_user_model.objects.create_superuser(
        username="phase3c_ws_admin",
        email="phase3c-ws-admin@example.invalid",
        password="Phase3C-Only-Synthetic-Password!",
    )
    headers = _authenticated_headers(client, platform_admin)

    async def scenario():
        communicator = WebsocketCommunicator(
            application,
            f"/ws/exam/stream/videoStream/{domain_data['user_a'].username}/",
            headers=headers,
        )
        connected, _ = await communicator.connect()
        assert connected is True
        await communicator.disconnect()

    async_to_sync(scenario)()


def test_authenticated_user_cannot_join_nonexistent_company_room(client, domain_data):
    headers = _authenticated_headers(client, domain_data["user_a"])

    async def scenario():
        communicator = WebsocketCommunicator(
            application,
            "/ws/exam/stream/videoStream/nonexistent_phase3c_company/",
            headers=headers,
        )
        connected, _ = await communicator.connect()
        if connected:
            await communicator.disconnect()
        assert connected is False

    async_to_sync(scenario)()
