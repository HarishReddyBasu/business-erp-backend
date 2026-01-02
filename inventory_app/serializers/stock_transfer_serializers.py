from rest_framework import serializers
from inventory_app.models import StockTransfer


class StockTransferSerializer(serializers.ModelSerializer):
    class Meta:
        model = StockTransfer
        fields = [
            "uuid_code",
            "transfer_number",
            "transfer_request",
            "source_warehouse",
            "source_outlet",
            "destination_warehouse",
            "destination_outlet",
            "executed_by",
            "received_by",
            "status",
            "executed_at",
            "received_at",
            "remarks",
        ]
        read_only_fields = [
            "uuid_code",
            "executed_at",
        ]
