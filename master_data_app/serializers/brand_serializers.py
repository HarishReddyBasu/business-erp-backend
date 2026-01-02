from rest_framework import serializers
from master_data_app.models import Brand

class BrandSerializer(serializers.ModelSerializer):
    class Meta:
        model=Brand
        fields = [
            "is_active",
            "created_at",
            "updated_at",
            "uuid_code",
            "brand_name",
            "brand_type",
        ]
        read_only_fields = ["created_at", "updated_at"]
