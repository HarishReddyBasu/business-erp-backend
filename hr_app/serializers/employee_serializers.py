from rest_framework import serializers
from hr_app.models import Employee

class EmployeeSerializer(serializers.ModelSerializer):
    class Meta:
        model = Employee
        fields = [
            "is_active",
            "created_at",
            "updated_at",
            "uuid_code",
            "user",
            "full_name",
            "department",
            "role",
            "email",
            "mobile_no",
            "address",
            "salary",
            "is_registered",
        ]
        read_only_fields = ["created_at", "updated_at"]
