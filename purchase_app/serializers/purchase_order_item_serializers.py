from rest_framework import serializers
from purchase_app.models import PurchaseOrderItem


class PurchaseOrderItemSerializer(serializers.ModelSerializer):
    class Meta:
        model = PurchaseOrderItem
        fields = [
            "uuid_code",
            "purchase_order",
            "product",
            "ordered_quantity",
            "received_quantity",
            "unit_price",
            "total_price",
            "is_active",
            "created_at",
            "updated_at",
        ]
        read_only_fields = [
            "uuid_code",
            "received_quantity",
            "total_price",
            "created_at",
            "updated_at",
        ]
