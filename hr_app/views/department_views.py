from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework import status

from hr_app.models import Department
from hr_app.serializers.department_serializers import DepartmentSerializer


@api_view(["GET", "POST"])
@permission_classes([IsAuthenticated])
def department_list(request):
    if request.method == "GET":
        departments = Department.objects.all()
        serializer = DepartmentSerializer(departments, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)

    elif request.method == "POST":
        serializer = DepartmentSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)

        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

@api_view(["GET", "PUT", "DELETE"])
@permission_classes([IsAuthenticated])
def department_update(request, uuid_code):
    try:
        department = Department.objects.get(uuid_code=uuid_code)
    except Department.DoesNotExist:
        return Response(
            {"message": f"Department {uuid_code} does not exist"},
            status=status.HTTP_404_NOT_FOUND
        )

    if request.method == "GET":
        serializer = DepartmentSerializer(department)
        return Response(serializer.data, status=status.HTTP_200_OK)

    elif request.method == "PUT":
        serializer = DepartmentSerializer(
            department,
            data=request.data,
            partial=True
        )
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_200_OK)

        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    elif request.method == "DELETE":
        department.is_active = False
        department.save(update_fields=["is_active"])

        return Response(
            {"message": f"Department {uuid_code} deactivated successfully"},
            status=status.HTTP_200_OK
        )