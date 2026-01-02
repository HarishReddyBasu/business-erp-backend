from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework import status

from hr_app.models import Employee
from hr_app.serializers.employee_serializers import EmployeeSerializer

@api_view(["GET", "POST"])
@permission_classes([IsAuthenticated])
def employee_list(request):
    if request.method == "GET":
        employees = Employee.objects.all()
        serializer = EmployeeSerializer(employees, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)

    elif request.method == "POST":
        serializer = EmployeeSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save(
                created_by=request.user.employee
            )
            return Response(serializer.data, status=status.HTTP_201_CREATED)

        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

@api_view(["GET", "PUT", "DELETE"])
@permission_classes([IsAuthenticated])
def employee_update(request, uuid_code):
    try:
        employee = Employee.objects.get(uuid_code=uuid_code)
    except Employee.DoesNotExist:
        return Response(
            {"message": f"Employee {uuid_code} does not exist"},
            status=status.HTTP_404_NOT_FOUND
        )

    if request.method == "GET":
        serializer = EmployeeSerializer(employee)
        return Response(serializer.data, status=status.HTTP_200_OK)

    elif request.method == "PUT":
        serializer = EmployeeSerializer(
            employee,
            data=request.data,
            partial=True
        )
        if serializer.is_valid():
            serializer.save(
                updated_by=request.user.employee
            )
            return Response(serializer.data, status=status.HTTP_200_OK)

        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    elif request.method == "DELETE":
        employee.is_active = False
        employee.updated_by = request.user.employee
        employee.save(update_fields=["is_active", "updated_by"])

        return Response(
            {"message": f"Employee {uuid_code} deactivated successfully"},
            status=status.HTTP_200_OK
        )
