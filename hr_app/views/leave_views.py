from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework import status

from hr_app.models import Leave, Employee
from hr_app.serializers.leave_serializers import LeaveRequestSerializer,LeaveReadSerializer

@api_view(["POST"])
@permission_classes([IsAuthenticated])
def leave_request_create(request):
    serializer = LeaveRequestSerializer(data=request.data)

    if not serializer.is_valid():
        return Response(
            serializer.errors,
            status=status.HTTP_400_BAD_REQUEST
        )

    leave = serializer.save(
        created_by=request.user.employee
    )

    return Response(
        {
            "message": "Leave request submitted successfully",
            "leave_id": leave.id,
            "status": leave.status,
            "total_days": leave.total_days,
        },
        status=status.HTTP_201_CREATED
    )

@api_view(["GET"])
@permission_classes([IsAuthenticated])
def leave_list(request):
    leaves = Leave.objects.select_related(
        "employee",
        "action_by"
    ).all()

    serializer = LeaveReadSerializer(leaves, many=True)

    return Response(
        serializer.data,
        status=status.HTTP_200_OK
    )

@api_view(["GET"])
@permission_classes([IsAuthenticated])
def leave_by_employee(request, employee_uuid):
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

    leaves = Leave.objects.filter(
        employee=employee
    ).order_by("-created_at")

    serializer = LeaveReadSerializer(leaves, many=True)

    return Response(
        serializer.data,
        status=status.HTTP_200_OK
    )
