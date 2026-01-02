from rest_framework import serializers
from master_data_app.models import ProductSupplier

class ProductSupplierSerializer(serializers.ModelSerializer):
    class Meta:
        model = ProductSupplier
        fields = [
            "is_active",
            "created_at",
            "updated_at",
            "product",
            "supplier",
            "purchasing_price",
            "lead_time_days",
            "minimum_order_quantity",
            "return_rate",
        ]
        read_only_fields = ["created_at","updated_at"]
        