from rest_framework import serializers
from outlet_app.models import OutletStock


class OutletStockSerializer(serializers.ModelSerializer):
    class Meta:
        model = OutletStock
        fields = [
            "uuid_code",
            "outlet",
            "product",
            "quantity",
            "created_at",
            "updated_at",
        ]
        read_only_fields = fields
