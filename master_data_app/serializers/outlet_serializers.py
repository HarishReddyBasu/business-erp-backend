from rest_framework import serializers
from master_data_app.models import Outlet

class OutletSerializer(serializers.ModelSerializer):
    class Meta:
        model = Outlet
        fields = [
            "is_active",
            "created_at",
            "updated_at",
            "uuid_code",
            "store_name",
            "store_location",
            "store_manager",
            "mobile_no",
        ]
        read_only_fields = ["created_at","updated_at"]
        