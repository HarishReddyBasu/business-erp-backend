from rest_framework import serializers
from inventory_app.models import Stock


class StockSerializer(serializers.ModelSerializer):
    available_quantity = serializers.SerializerMethodField()

    class Meta:
        model = Stock
        fields = [
            "uuid_code",
            "product",
            "warehouse",
            "outlet",
            "quantity_on_hand",
            "reserved_quantity",
            "available_quantity",
            "updated_at",
        ]
        read_only_fields = fields

    def get_available_quantity(self, obj):
        return obj.quantity_on_hand - obj.reserved_quantity
