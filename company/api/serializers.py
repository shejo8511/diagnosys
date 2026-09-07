"""Explicit Company API representations and transport validation."""

from rest_framework import serializers

from company.models import City, Company, Country, Membership, Province


class NamedResourceSerializer(serializers.ModelSerializer):
    class Meta:
        fields = ("id", "name")


class CountrySerializer(NamedResourceSerializer):
    class Meta(NamedResourceSerializer.Meta):
        model = Country


class ProvinceSerializer(NamedResourceSerializer):
    class Meta(NamedResourceSerializer.Meta):
        model = Province


class CitySerializer(NamedResourceSerializer):
    class Meta(NamedResourceSerializer.Meta):
        model = City


class MembershipSerializer(NamedResourceSerializer):
    class Meta(NamedResourceSerializer.Meta):
        model = Membership


class CompanySerializer(serializers.ModelSerializer):
    country = CountrySerializer(read_only=True)
    province = ProvinceSerializer(read_only=True)
    city = CitySerializer(read_only=True)
    membership = MembershipSerializer(read_only=True)

    class Meta:
        model = Company
        fields = (
            "id",
            "company_name",
            "name",
            "last_name",
            "identification",
            "identification_type",
            "phone",
            "address",
            "country",
            "province",
            "city",
            "membership",
            "enable_custom_signature",
            "custom_signature_text",
            "registration_date",
            "date_updated",
            "enabled",
        )
        read_only_fields = fields


class CompanyProfileInputSerializer(serializers.Serializer):
    company_name = serializers.CharField(max_length=50, required=False)
    name = serializers.CharField(max_length=50, required=False)
    last_name = serializers.CharField(max_length=50, required=False)
    identification = serializers.CharField(max_length=13, required=False)
    identification_type = serializers.ChoiceField(
        choices=Company.TYPE_IDENTI, required=False
    )
    phone = serializers.CharField(max_length=10, required=False)
    address = serializers.CharField(max_length=500, required=False)
    country_id = serializers.IntegerField(min_value=1, required=False)
    province_id = serializers.IntegerField(min_value=1, required=False)
    city_id = serializers.IntegerField(min_value=1, required=False)
    enable_custom_signature = serializers.BooleanField(required=False)
    custom_signature_text = serializers.CharField(
        max_length=255, allow_blank=True, allow_null=True, required=False
    )


class ManagedUserInputSerializer(serializers.Serializer):
    username = serializers.CharField(max_length=150, required=False)
    email = serializers.EmailField(required=False)
    first_name = serializers.CharField(max_length=150, allow_blank=True, required=False)
    last_name = serializers.CharField(max_length=150, allow_blank=True, required=False)


class CompanyUpdateSerializer(serializers.Serializer):
    company = CompanyProfileInputSerializer(required=False)
    user = ManagedUserInputSerializer(required=False)

    def validate(self, attrs):
        if not attrs.get("company") and not attrs.get("user"):
            raise serializers.ValidationError("At least one update is required.")
        return attrs
