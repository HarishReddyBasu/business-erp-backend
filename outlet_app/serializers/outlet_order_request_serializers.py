from rest_framework import serializers
from outlet_app.models import OutletOrderRequest


class OutletOrderRequestSerializer(serializers.ModelSerializer):
    class Meta:
        model = OutletOrderRequest
        fields = [
            "uuid_code",
            "request_number",
            "outlet",
            "status",
            "remarks",
            "created_at",
            "updated_at",
        ]
        read_only_fields = [
            "uuid_code",
            "request_number",
            "created_at",
            "updated_at",
        ]
