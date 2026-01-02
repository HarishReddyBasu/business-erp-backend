from rest_framework import serializers
from purchase_app.models import GRN


class GRNSerializer(serializers.ModelSerializer):
    class Meta:
        model = GRN
        fields = [
            "uuid_code",
            "purchase_order",
            "grn_date",
            "warehouse",
            "status",
            "received_by",
            "remarks",
            "is_active",
            "created_at",
            "updated_at",
        ]
        read_only_fields = [
            "uuid_code",
            "status",
            "created_at",
            "updated_at",
        ]
