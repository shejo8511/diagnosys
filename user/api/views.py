"""Session and user API adapters over Django auth and Phase 6 services."""

from django.contrib.auth import authenticate, login, logout
from django.middleware.csrf import get_token
from rest_framework.authentication import SessionAuthentication
from rest_framework import status
from rest_framework.exceptions import AuthenticationFailed, NotFound
from rest_framework.permissions import AllowAny, IsAuthenticated
from rest_framework.response import Response
from rest_framework.views import APIView

from company.selectors import get_manageable_user
from company.services import change_managed_user_password
from security_audit.catalog import (
    AuditEventType,
    AuditOutcome,
    AuditResourceType,
    RateScope,
)
from security_audit.rate_limits import enforce_api_rate_limit
from security_audit.services import record_event, record_event_best_effort

from .serializers import (
    PasswordChangeSerializer,
    SessionCredentialSerializer,
    UserSerializer,
)


class CsrfBootstrapView(APIView):
    authentication_classes = ()
    permission_classes = (AllowAny,)

    def get(self, request):
        return Response({"csrf_token": get_token(request)})


class SessionView(APIView):
    def get_permissions(self):
        if self.request.method == "POST":
            return [AllowAny()]
        return [IsAuthenticated()]

    def post(self, request):
        # DRF normally enforces CSRF only after a session has authenticated.
        # Login is the intentional anonymous exception, so enforce it directly.
        SessionAuthentication().enforce_csrf(request)
        username = str(request.data.get("username", "")).strip().casefold()
        enforce_api_rate_limit(
            request,
            RateScope.AUTH_LOGIN,
            f"credential:{username}",
            include_network=True,
        )
        serializer = SessionCredentialSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        user = authenticate(request=request, **serializer.validated_data)
        if user is None:
            record_event_best_effort(
                event_type=AuditEventType.AUTH_LOGIN_FAILURE,
                actor=None,
                resource_type=AuditResourceType.USER,
                resource_id="credential",
                outcome=AuditOutcome.FAILURE,
            )
            raise AuthenticationFailed("Invalid credentials.")
        record_event(
            event_type=AuditEventType.AUTH_LOGIN_SUCCESS,
            actor=user,
            resource_type=AuditResourceType.USER,
            resource_id=user.pk,
        )
        login(request, user)
        return Response(UserSerializer(user).data)

    def delete(self, request):
        actor = request.user
        record_event_best_effort(
            event_type=AuditEventType.AUTH_LOGOUT,
            actor=actor,
            resource_type=AuditResourceType.USER,
            resource_id=actor.pk,
        )
        logout(request)
        return Response(status=status.HTTP_204_NO_CONTENT)


class CurrentUserView(APIView):
    def get(self, request):
        return Response(UserSerializer(request.user).data)


class ManagedPasswordView(APIView):
    def post(self, request, user_id):
        enforce_api_rate_limit(
            request, RateScope.PASSWORD_CHANGE, f"target:{user_id}"
        )
        serializer = PasswordChangeSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        try:
            target = get_manageable_user(request.user, user_id)
        except request.user.__class__.DoesNotExist:
            raise NotFound from None
        changed = change_managed_user_password(
            actor=request.user,
            target_user_id=target.pk,
            new_password=serializer.validated_data["password"],
        )
        return Response(UserSerializer(changed).data)
