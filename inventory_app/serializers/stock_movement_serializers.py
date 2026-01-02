from rest_framework import serializers
from inventory_app.models import StockMovement


class StockMovementSerializer(serializers.ModelSerializer):
    class Meta:
        model = StockMovement
        fields = [
            "uuid_code",
            "product",
            "warehouse",
            "outlet",
            "movement_type",
            "quantity",
            "reference_model",
            "reference_id",
            "remarks",
            "created_at",
        ]
        read_only_fields = [
            "uuid_code",
            "created_at",
        ]
