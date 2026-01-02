from rest_framework import serializers
from inventory_app.models import StockTransferRequest


class StockTransferRequestSerializer(serializers.ModelSerializer):
    class Meta:
        model = StockTransferRequest
        fields = [
            "uuid_code",
            "request_number",
            "source_warehouse",
            "destination_outlet",
            "requested_by",
            "approved_by",
            "approved_at",
            "status",
            "remarks",
            "created_at",
            "updated_at",
        ]
        read_only_fields = [
            "uuid_code",
            "approved_by",
            "approved_at",
            "created_at",
            "updated_at",
        ]
