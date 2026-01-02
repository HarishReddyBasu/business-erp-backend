from rest_framework import serializers
from purchase_app.models import GRNItem


class GRNItemSerializer(serializers.ModelSerializer):
    class Meta:
        model = GRNItem
        fields = [
            "uuid_code",
            "grn",
            "purchase_order_item",
            "received_quantity",
            "remarks",
            "is_active",
            "created_at",
            "updated_at",
        ]
        read_only_fields = [
            "uuid_code",
            "created_at",
            "updated_at",
        ]
