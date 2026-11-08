"""Patient API adapters over authorized selectors and the creation service."""

from django.db.models import Q
from django.core.exceptions import ValidationError as DomainValidationError
from django.http import Http404
from django.core.paginator import InvalidPage, Paginator
from django.utils.cache import patch_vary_headers
from rest_framework import status
from rest_framework.exceptions import ValidationError
from rest_framework.response import Response
from rest_framework.views import APIView
from rest_framework.parsers import JSONParser

from diagnosys_api.exceptions import Conflict
from diagnosys_api.pagination import BoundedPageNumberPagination
from company.selectors import company_for_actor
from patient.models import Patient
from patient.selectors import (
    find_patient_by_identification,
    get_patient_for_actor,
    patients_for_actor,
)
from patient.services import get_or_create_patient, update_patient
from patient.concurrency import (
    patient_etag, InvalidPatientRevision, MissingPatientRevision,
    StalePatientRevision, PatientIdentificationConflict,
)
from security_audit.catalog import RateScope
from security_audit.rate_limits import enforce_api_rate_limit

from .serializers import PatientCreateSerializer, PatientSerializer, PatientUpdateSerializer, PatientSearchSerializer
from .exceptions import IdentificationConflict, PreconditionFailed, PreconditionRequired
from .rate_limits import enforce_patient_update_limit


PATIENT_ORDERING = {
    "full_name": "full_name",
    "-full_name": "-full_name",
    "date_updated": "date_updated",
    "-date_updated": "-date_updated",
}


class PatientListCreateView(APIView):
    pagination_class = BoundedPageNumberPagination

    def get(self, request):
        queryset = patients_for_actor(request.user)
        search = request.query_params.get("search")
        if search:
            queryset = queryset.filter(
                Q(identification__icontains=search)
                | Q(full_name__icontains=search)
            )
        ordering_input = request.query_params.get("ordering", "-date_updated")
        try:
            ordering = PATIENT_ORDERING[ordering_input]
        except KeyError:
            raise ValidationError({"ordering": ["Unsupported ordering value."]}) from None
        queryset = queryset.order_by(ordering, "pk")

        paginator = self.pagination_class()
        page = paginator.paginate_queryset(queryset, request, view=self)
        return paginator.get_paginated_response(PatientSerializer(page, many=True).data)

    def post(self, request):
        enforce_api_rate_limit(request, RateScope.PATIENT_CREATE)
        serializer = PatientCreateSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        company = company_for_actor(request.user)
        if company is None:
            raise Conflict("The actor has no current Company context.")
        values = serializer.validated_data
        existing = find_patient_by_identification(
            request.user, values["identification"]
        )
        patient = get_or_create_patient(
            actor=request.user,
            company_id=company.pk,
            identification=values["identification"],
            full_name=values["full_name"],
            birthday=values["birthday"],
        )
        response_status = status.HTTP_200_OK if existing else status.HTTP_201_CREATED
        return Response(PatientSerializer(patient).data, status=response_status)


class PatientDetailView(APIView):
    def get(self, request, patient_id):
        try:
            patient = get_patient_for_actor(request.user, patient_id)
        except Patient.DoesNotExist:
            raise Http404 from None
        return Response(PatientSerializer(patient).data, headers={'ETag': patient_etag(patient)})

    def patch(self, request, patient_id):
        try:
            authorized = get_patient_for_actor(request.user, patient_id)
            enforce_patient_update_limit(request, authorized_patient=authorized)
            serializer = PatientUpdateSerializer(data=request.data, partial=True)
            serializer.is_valid(raise_exception=True)
            patient = update_patient(
                actor=request.user, patient_id=patient_id,
                expected_etag=request.headers.get('If-Match'),
                values=serializer.validated_data,
            )
        except Patient.DoesNotExist:
            raise Http404 from None
        except MissingPatientRevision:
            raise PreconditionRequired from None
        except InvalidPatientRevision:
            raise ValidationError({'If-Match': ['Expected one strong Patient ETag.']}) from None
        except StalePatientRevision:
            raise PreconditionFailed from None
        except PatientIdentificationConflict:
            raise IdentificationConflict from None
        except DomainValidationError as exc:
            raise ValidationError(getattr(exc, 'message_dict', exc.messages)) from None
        return Response(PatientSerializer(patient).data, headers={'ETag': patient_etag(patient)})


class PatientSearchView(APIView):
    """Private, non-cacheable read adapter; request terms never leave the body."""
    parser_classes = [JSONParser]

    def finalize_response(self, request, response, *args, **kwargs):
        response = super().finalize_response(request, response, *args, **kwargs)
        response['Cache-Control'] = 'private, no-store'
        response['Pragma'] = 'no-cache'
        patch_vary_headers(response, ['Cookie'])
        return response

    def post(self, request):
        # Existing limiter derives actor/company server-side; no query or hash of
        # the query is passed to it. Invalid authenticated attempts share quota.
        enforce_api_rate_limit(request, RateScope.PATIENT_SEARCH)
        if request.query_params:
            raise ValidationError({'request': ['Use the JSON request body.']})
        serializer = PatientSearchSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        values = serializer.validated_data
        queryset = patients_for_actor(request.user).filter(
            Q(identification__icontains=values['query'])
            | Q(full_name__icontains=values['query'])
        ).order_by(PATIENT_ORDERING[values['ordering']], 'pk')
        paginator = Paginator(queryset, BoundedPageNumberPagination.page_size)
        try:
            page = paginator.page(values['page'])
        except InvalidPage:
            raise ValidationError({'page': ['Page is unavailable.']}) from None
        return Response({
            'count': paginator.count,
            'page': page.number,
            'page_size': paginator.per_page,
            'total_pages': paginator.num_pages,
            'results': PatientSerializer(page.object_list, many=True).data,
        })
