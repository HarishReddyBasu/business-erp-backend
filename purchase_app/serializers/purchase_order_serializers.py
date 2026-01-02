from rest_framework import serializers
from purchase_app.models import PurchaseOrder


class PurchaseOrderSerializer(serializers.ModelSerializer):
    class Meta:
        model = PurchaseOrder
        fields = [
            "uuid_code",
            "supplier",
            "po_date",
            "expected_delivery_date",
            "status",
            "total_amount",
            "remarks",
            "ordered_by",
            "is_active",
            "created_at",
            "updated_at",
        ]
        read_only_fields = [
            "uuid_code",
            "total_amount",
            "created_at",
            "updated_at",
        ]
