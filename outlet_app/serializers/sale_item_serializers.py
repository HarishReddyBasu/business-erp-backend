from rest_framework import serializers
from outlet_app.models import SaleItem


class SaleItemSerializer(serializers.ModelSerializer):
    class Meta:
        model = SaleItem
        fields = [
            "uuid_code",
            "sale",
            "product",
            "quantity",
            "unit_price",
            "line_total",
            "created_at",
            "updated_at",
        ]
        read_only_fields = [
            "uuid_code",
            "line_total",
            "created_at",
            "updated_at",
        ]
