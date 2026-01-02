from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework import status

from hr_app.models import Role
from hr_app.serializers.role_serializers import RoleSerializer

@api_view(["GET", "POST"])
@permission_classes([IsAuthenticated])
def role_list(request):
    if request.method == "GET":
        roles = Role.objects.all()
        serializer = RoleSerializer(roles, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)

    elif request.method == "POST":
        serializer = RoleSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)

        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

@api_view(["GET", "PUT", "DELETE"])
@permission_classes([IsAuthenticated])
def role_update(request, uuid_code):
    try:
        role = Role.objects.get(uuid_code=uuid_code)
    except Role.DoesNotExist:
        return Response(
            {"message": f"Role {uuid_code} does not exist"},
            status=status.HTTP_404_NOT_FOUND
        )

    if request.method == "GET":
        serializer = RoleSerializer(role)
        return Response(serializer.data, status=status.HTTP_200_OK)

    elif request.method == "PUT":
        serializer = RoleSerializer(
            role,
            data=request.data,
            partial=True
        )
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_200_OK)

        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    elif request.method == "DELETE":
        role.is_active = False
        role.save(update_fields=["is_active"])

        return Response(
            {"message": f"Role {uuid_code} deactivated successfully"},
            status=status.HTTP_200_OK
        )