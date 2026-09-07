"""Authorized read operations for the Organization / Company domain."""

from django.db.models import Q

from .authorization import companies_manageable_by, users_manageable_by


def company_for_actor(actor):
    """Return the company directly attached to the actor, when one exists."""
    return companies_manageable_by(actor).select_related(
        "user", "membership", "country", "province", "city"
    ).filter(user_id=actor.pk).first()


def get_company_for_actor(actor, company_id):
    """Return one manageable company or raise Company.DoesNotExist."""
    return companies_manageable_by(actor).select_related(
        "user", "membership", "country", "province", "city"
    ).get(pk=company_id)


def manageable_companies(actor, search_term=None):
    """Return the actor's enabled company scope with the current search rules."""
    queryset = companies_manageable_by(actor).select_related("user").filter(enabled=True)
    if search_term:
        queryset = queryset.filter(
            Q(company_name__icontains=search_term)
            | Q(identification__icontains=search_term)
        )
    return queryset.order_by("-date_updated")


def get_manageable_user(actor, user_id):
    """Return a password-manageable user or raise User.DoesNotExist."""
    return users_manageable_by(actor).get(pk=user_id)


def company_location_options(company):
    """Return enabled location querysets coherent with an existing company."""
    from .models import City, Country, Province

    return {
        "countries": Country.objects.filter(enabled=True),
        "provinces": Province.objects.filter(country=company.country, enabled=True),
        "cities": City.objects.filter(province=company.province, enabled=True),
    }


def get_company_location_selection(*, country_id, province_id, city_id):
    """Resolve one enabled, internally coherent location selection."""
    from .models import City, Country, Province

    country = Country.objects.filter(enabled=True).get(pk=country_id)
    province = Province.objects.filter(enabled=True, country=country).get(
        pk=province_id
    )
    city = City.objects.filter(
        enabled=True, country=country, province=province
    ).get(pk=city_id)
    return country, province, city
