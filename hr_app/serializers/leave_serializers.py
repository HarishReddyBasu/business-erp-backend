from rest_framework import serializers
from hr_app.models import Leave, Employee


class LeaveRequestSerializer(serializers.ModelSerializer):
    employee_uuid = serializers.CharField(write_only=True)

    class Meta:
        model = Leave
        fields = [
            "employee_uuid",
            "leave_from",
            "leave_to",
            "reason",
        ]

    def validate(self, data):
        # Validate employee
        try:
            employee = Employee.objects.get(
                uuid_code=data["employee_uuid"],
                is_active=True
            )
        except Employee.DoesNotExist:
            raise serializers.ValidationError(
                {"employee_uuid": "Invalid or inactive employee"}
            )

        # Validate date range
        if data["leave_to"] < data["leave_from"]:
            raise serializers.ValidationError(
                {"leave_to": "Leave end date cannot be before start date"}
            )

        data["employee"] = employee
        return data

    def create(self, validated_data):
        validated_data.pop("employee_uuid")
        return Leave.objects.create(**validated_data)


class LeaveReadSerializer(serializers.ModelSerializer):
    employee_uuid = serializers.CharField(
        source="employee.uuid_code",
        read_only=True
    )
    employee_name = serializers.CharField(
        source="employee.full_name",
        read_only=True
    )
    action_by_name = serializers.CharField(
        source="action_by.full_name",
        read_only=True
    )

    class Meta:
        model = Leave
        fields = [
            "employee_uuid",
            "employee_name",
            "leave_from",
            "leave_to",
            "total_days",
            "reason",
            "status",
            "action_by_name",
            "action_at",
            "created_at",
        ]
