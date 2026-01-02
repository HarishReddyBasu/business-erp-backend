from rest_framework.decorators import api_view,permission_classes
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework import status

from master_data_app.models import Category
from master_data_app.serializers.category_serializers import CategorySerializer

@api_view(["GET","POST"])
@permission_classes([IsAuthenticated])
def category_list(request):
    if request.method == "GET":
        category = Category.objects.all()
        serializer = CategorySerializer(category, many = True)
        return Response(serializer.data, status=status.HTTP_200_OK)
    elif request.method =="POST":
        serializer = CategorySerializer(data = request.data)

        if serializer.is_valid():
            serializer.save(
                created_by = request.user.employee
            )
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        else:
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
        
@api_view(["GET","PUT","DELETE"])
@permission_classes([IsAuthenticated])
def category_update(request,category_code):
    try:
        category = Category.objects.get(uuid_code=category_code)
    except Category.DoesNotExist:
        return Response(
            {"Message":"Category not found"},
            status=status.HTTP_404_NOT_FOUND
        )
    if request.method == "GET":
        serializer = CategorySerializer(category)
        return Response(serializer.data, status=status.HTTP_200_OK)
    elif request.method == "PUT":
        serializer = CategorySerializer(category, data = request.data, partial=True)
        if serializer.is_valid():
            serializer.save(
                updated_by = request.user.employee
            )
            return Response(serializer.data, status=status.HTTP_202_ACCEPTED)
        else:
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    elif request.method == "DELETE":
        category.is_active = False
        category.updated_by = request.user.employee
        category.save(
            update_fields=["is_active","updated_by"]
        )
        return Response(
            {"Message":"Category deactivated successfully"},
            status=status.HTTP_200_OK
        )
    