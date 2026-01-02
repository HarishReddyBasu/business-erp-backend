from rest_framework import serializers
from outlet_app.models import OutletOrderRequestItem


class OutletOrderRequestItemSerializer(serializers.ModelSerializer):
    class Meta:
        model = OutletOrderRequestItem
        fields = [
            "uuid_code",
            "order_request",
            "product",
            "requested_quantity",
            "remarks",
            "created_at",
            "updated_at",
        ]
        read_only_fields = [
            "uuid_code",
            "created_at",
            "updated_at",
        ]
