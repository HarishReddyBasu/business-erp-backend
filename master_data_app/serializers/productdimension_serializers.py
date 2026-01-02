from rest_framework import serializers
from master_data_app.models import ProductDimension

class ProductDimensionSerializer(serializers.ModelSerializer):
    class Meta:
        model = ProductDimension
        fields = [
            "is_active",
            "created_at",
            "updated_at",
            "product",
            "measurement",
            "value",
        ]
        read_only_fields = ["created_at","updated_at"]
        