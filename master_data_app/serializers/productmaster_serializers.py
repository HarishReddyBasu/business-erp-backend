from rest_framework import serializers
from master_data_app.models import ProductMaster

class ProductMasterSerializer(serializers.ModelSerializer):
    class Meta:
        model = ProductMaster
        fields = [
            "is_active",
            "created_at",
            "updated_at",
            "uuid_code",
            "product_name",
            "description",
            "category",
            "brand",
            "image_url",
        ]
        read_only_fields = ["created_at","updated_at"]
        