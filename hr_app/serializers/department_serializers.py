from rest_framework import serializers
from hr_app.models import Department

class DepartmentSerializer(serializers.ModelSerializer):
    class Meta:
        model = Department
        fields = [
            "is_active",
            "created_at",
            "updated_at",
            "uuid_code",
            "dept_name",
        ]
        read_only_fields = ["created_at","updated_at"]