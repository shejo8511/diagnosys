"""
ASGI config for exam_core project.

It exposes the ASGI callable as a module-level variable named ``application``.

For more information on this file, see
https://docs.djangoproject.com/en/4.2/howto/deployment/asgi/
"""

import os
from django.core.asgi import get_asgi_application
# Channels para Socket Video
from channels.routing import ProtocolTypeRouter, URLRouter
from channels.auth import AuthMiddlewareStack
from channels.security.websocket import AllowedHostsOriginValidator

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'exam_core.settings')

# Initialize Django before routing imports consumers and their model scopes.
# A standalone Daphne process has not already loaded WSGI or pytest's registry.
django_asgi_application = get_asgi_application()
import exam.routing  # noqa: E402

application = ProtocolTypeRouter({
    "http": django_asgi_application,
    "websocket": AllowedHostsOriginValidator(
        AuthMiddlewareStack(URLRouter(exam.routing.websocket_urlpatterns))
    ),
})
