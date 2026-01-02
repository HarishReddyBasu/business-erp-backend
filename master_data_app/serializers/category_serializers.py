from rest_framework import serializers
from master_data_app.models import Category

class CategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields = [
            "is_active",
            "created_at",
            "updated_at",
            "uuid_code",
            "category_name",
            "parent_category",
            "description",
        ]
        read_only_fields = ["created_at","updated_at"]

    def validate(self, data):
        if self.instance is None:
            description = data.get("description","").strip()
            if not description:
                raise serializers.ValidationError(
                    {
                        "description": "Description is required while creating a category"
                    }
                )
        return data
    