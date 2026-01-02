from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework import status

from master_data_app.models import ProductMaster
from master_data_app.serializers.productmaster_serializers import ProductMasterSerializer

@api_view(["GET","POST"])
@permission_classes([IsAuthenticated])
def productmaster_list(request):
    if request.method == "GET":
        productmaster = ProductMaster.objects.all()
        serializer = ProductMasterSerializer(productmaster, many = True)
        return Response(serializer.data, status=status.HTTP_200_OK)
    elif request.method == "POST":
        serializer = ProductMasterSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save(
                created_by = request.user.employee
            )
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        else:
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

@api_view(["GET","PUT","DELETE"])
@permission_classes([IsAuthenticated])
def productmaster_update(request, product_code):
    try:
        productmaster = ProductMaster.objects.get(uuid_code=product_code)
    except ProductMaster.DoesNotExist:
        return Response(
            {"message":f"product master with {product_code} does not exist"},
            status=status.HTTP_404_NOT_FOUND
        )
    if request.method == "GET":
        serializer = ProductMasterSerializer(productmaster)
        return Response(serializer.data, status=status.HTTP_200_OK)
    elif request.method == "PUT":
        serializer = ProductMasterSerializer(productmaster, data=request.data, partial=True)
        if serializer.is_valid():
            serializer.save(
                updated_by = request.user.employee
            )
            return Response(serializer.data, status=status.HTTP_202_ACCEPTED)
        else:
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    elif request.method == "DELETE":
        productmaster.is_active = False
        productmaster.updated_by = request.user.employee
        productmaster.save(
            update_fields=["is_active","updated_by"]
        )
        return Response(
            {"message":f"product master {product_code} is deactivated successfully"},
            status=status.HTTP_200_OK
        )