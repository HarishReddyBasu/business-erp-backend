from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework import status

from hr_app.models import Attendance, Employee
from hr_app.serializers.attendance_serializers import (
    AttendanceScanSerializer,
    AttendanceReadSerializer
)

@api_view(["POST"])
@permission_classes([IsAuthenticated])
def attendance_scan(request):
    serializer = AttendanceScanSerializer(data=request.data)

    if not serializer.is_valid():
        return Response(
            serializer.errors,
            status=status.HTTP_400_BAD_REQUEST
        )

    attendance = serializer.save()

    return Response(
        {
            "message": "Attendance recorded successfully",
            "employee_uuid": attendance.employee.uuid_code,
            "scan_type": attendance.scan_type,
            "attendance_date": attendance.attendance_date,
            "attendance_time": attendance.attendance_time,
        },
        status=status.HTTP_201_CREATED
    )

@api_view(["GET"])
@permission_classes([IsAuthenticated])
def attendance_list(request):
    attendances = Attendance.objects.select_related("employee").all()

    serializer = AttendanceReadSerializer(attendances, many=True)

    return Response(
        serializer.data,
        status=status.HTTP_200_OK
    )

@api_view(["GET"])
@permission_classes([IsAuthenticated])
def attendance_by_employee(request, employee_uuid):
    try:
        employee = Employee.objects.get(
            uuid_code=employee_uuid,
            is_active=True
        )
    except Employee.DoesNotExist:
        return Response(
            {"message": "Employee not found"},
            status=status.HTTP_404_NOT_FOUND
        )

    attendances = Attendance.objects.filter(
        employee=employee
    ).order_by("attendance_date", "attendance_time")

    serializer = AttendanceReadSerializer(attendances, many=True)

    return Response(
        serializer.data,
        status=status.HTTP_200_OK
    )
