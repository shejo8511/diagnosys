"""Company API adapters over Phase 6 selectors and services."""

from django.http import Http404
from rest_framework.response import Response
from rest_framework.views import APIView

from company.models import City, Country, Province
from company.selectors import (
    company_for_actor,
    get_company_location_selection,
)
from company.services import (
    COMPANY_EDIT_FIELDS,
    USER_EDIT_FIELDS,
    update_company_account,
)

from .serializers import CompanySerializer, CompanyUpdateSerializer


class CurrentCompanyView(APIView):
    def _company(self, request):
        company = company_for_actor(request.user)
        if company is None:
            raise Http404
        return company

    def get(self, request):
        return Response(CompanySerializer(self._company(request)).data)

    def patch(self, request):
        company = self._company(request)
        serializer = CompanyUpdateSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        profile_input = serializer.validated_data.get("company", {})
        user_input = serializer.validated_data.get("user", {})

        company_data = {field: getattr(company, field) for field in COMPANY_EDIT_FIELDS}
        company_data.update(
            {key: value for key, value in profile_input.items() if not key.endswith("_id")}
        )
        if any(key.endswith("_id") for key in profile_input):
            try:
                country, province, city = get_company_location_selection(
                    country_id=profile_input.get("country_id", company.country_id),
                    province_id=profile_input.get("province_id", company.province_id),
                    city_id=profile_input.get("city_id", company.city_id),
                )
            except (Country.DoesNotExist, Province.DoesNotExist, City.DoesNotExist):
                raise Http404 from None
            company_data.update(country=country, province=province, city=city)

        managed_user = company.user
        user_data = {field: getattr(managed_user, field) for field in USER_EDIT_FIELDS}
        user_data.update(user_input)
        updated = update_company_account(
            actor=request.user,
            company_id=company.pk,
            company_data=company_data,
            user_data=user_data,
        )
        return Response(CompanySerializer(updated).data)
