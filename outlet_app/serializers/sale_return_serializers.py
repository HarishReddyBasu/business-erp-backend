from rest_framework import serializers
from outlet_app.models import SaleReturn


class SaleReturnSerializer(serializers.ModelSerializer):
    class Meta:
        model = SaleReturn
        fields = [
            "uuid_code",
            "sale",
            "product",
            "returned_quantity",
            "reason",
            "created_at",
            "updated_at",
        ]
        read_only_fields = [
            "uuid_code",
            "created_at",
            "updated_at",
        ]
