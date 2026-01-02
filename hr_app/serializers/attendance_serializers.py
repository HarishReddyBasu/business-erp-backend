from rest_framework import serializers
from hr_app.models import Attendance, Employee


class AttendanceScanSerializer(serializers.ModelSerializer):
    employee_uuid = serializers.CharField(write_only=True)

    class Meta:
        model = Attendance
        fields = [
            "employee_uuid",
            "attendance_date",
            "attendance_time",
            "scan_type",
            "source",
        ]

    def validate(self, data):
        try:
            employee = Employee.objects.get(
                uuid_code=data["employee_uuid"],
                is_active=True
            )
        except Employee.DoesNotExist:
            raise serializers.ValidationError(
                {"employee_uuid": "Invalid or inactive employee"}
            )

        data["employee"] = employee
        return data

    def create(self, validated_data):
        validated_data.pop("employee_uuid")
        return Attendance.objects.create(**validated_data)
    
    
class AttendanceReadSerializer(serializers.ModelSerializer):
    employee_uuid = serializers.CharField(
        source="employee.uuid_code",
        read_only=True
    )
    employee_name = serializers.CharField(
        source="employee.full_name",
        read_only=True
    )

    class Meta:
        model = Attendance
        fields = [
            "employee_uuid",
            "employee_name",
            "attendance_date",
            "attendance_time",
            "scan_type",
            "source",
            "created_at",
        ]