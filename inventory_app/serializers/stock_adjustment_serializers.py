from rest_framework import serializers
from inventory_app.models import StockAdjustment


class StockAdjustmentSerializer(serializers.ModelSerializer):
    class Meta:
        model = StockAdjustment
        fields = [
            "uuid_code",
            "adjustment_number",
            "product",
            "warehouse",
            "outlet",
            "quantity",
            "reason",
            "remarks",
            "adjusted_by",
            "created_at",
        ]
        read_only_fields = [
            "uuid_code",
            "created_at",
        ]
