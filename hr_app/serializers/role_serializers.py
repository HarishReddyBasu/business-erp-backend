from rest_framework import serializers
from hr_app.models import Role

class RoleSerializer(serializers.ModelSerializer):
    class Meta:
        model = Role
        fields = [
            "is_active",
            "created_at",
            "updated_at",
            "uuid_code",
            "role_name",
            "description",
        ]
        read_only_fields = ["created_at", "updated_at"]
