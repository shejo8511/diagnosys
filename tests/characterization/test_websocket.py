from asgiref.sync import async_to_sync
from channels.testing import WebsocketCommunicator
import pytest
from django.conf import settings

from exam_core.asgi import application


pytestmark = [
    pytest.mark.characterization,
    pytest.mark.websocket,
    pytest.mark.integration,
    pytest.mark.django_db(transaction=True),
]


def _authenticated_headers(client, user):
    client.force_login(user)
    session_cookie = client.cookies[settings.SESSION_COOKIE_NAME].value
    return [
        (
            b"cookie",
            f"{settings.SESSION_COOKIE_NAME}={session_cookie}".encode("ascii"),
        ),
        (b"origin", b"http://testserver"),
    ]


def test_websocket_connects_and_disconnects(client, domain_data):
    headers = _authenticated_headers(client, domain_data["user_a"])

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


def test_websocket_echoes_basic_message(client, domain_data):
    headers = _authenticated_headers(client, domain_data["user_a"])

    async def scenario():
        communicator = WebsocketCommunicator(
            application,
            f"/ws/exam/stream/videoStream/{domain_data['user_a'].username}/",
            headers=headers,
        )
        connected, _ = await communicator.connect()
        assert connected is True
        await communicator.send_to(text_data="synthetic-frame-token")
        response = await communicator.receive_json_from()
        assert response == {"message": "synthetic-frame-token"}
        await communicator.disconnect()

    async_to_sync(scenario)()


def test_websocket_room_group_broadcasts_to_two_members(client, domain_data):
    headers = _authenticated_headers(client, domain_data["user_a"])

    async def scenario():
        path = f"/ws/exam/stream/videoStream/{domain_data['user_a'].username}/"
        first = WebsocketCommunicator(
            application, path, headers=headers
        )
        second = WebsocketCommunicator(
            application, path, headers=headers
        )
        assert (await first.connect())[0] is True
        assert (await second.connect())[0] is True
        await first.send_to(text_data="synthetic-group-message")
        assert await first.receive_json_from() == {"message": "synthetic-group-message"}
        assert await second.receive_json_from() == {"message": "synthetic-group-message"}
        await first.disconnect()
        await second.disconnect()

    async_to_sync(scenario)()
