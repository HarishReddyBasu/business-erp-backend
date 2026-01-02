from rest_framework import serializers
from master_data_app.models import Warehouse

class WarehouseSerializer(serializers.ModelSerializer):
    class Meta:
        model = Warehouse
        fields = [
            "is_active",
            "created_at",
            "updated_at",
            "uuid_code",
            "warehouse_name",
            "parent_warehouse",
            "warehouse_location",
            "warehouse_manager",
            "mobile_no",
            "warehouse_type",
        ]
        read_only_fields = ["created_at","updated_at"]
        