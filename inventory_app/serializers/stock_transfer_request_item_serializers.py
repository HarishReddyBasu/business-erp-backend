from rest_framework import serializers
from inventory_app.models import StockTransferRequestItem


class StockTransferRequestItemSerializer(serializers.ModelSerializer):
    class Meta:
        model = StockTransferRequestItem
        fields = [
            "uuid_code",
            "transfer_request",
            "product",
            "requested_quantity",
            "remarks",
            "created_at",
        ]
        read_only_fields = [
            "uuid_code",
            "created_at",
        ]
