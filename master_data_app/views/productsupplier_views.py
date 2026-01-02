from rest_framework.decorators import api_view,permission_classes
from rest_framework.permissions import IsAuthenticated
from rest_framework import status
from rest_framework.response import Response

from master_data_app.models import ProductSupplier
from master_data_app.serializers.productsupplier_serializers import ProductSupplierSerializer

@api_view(["GET","POST"])
@permission_classes([IsAuthenticated])
def productsupplier_list(request):
    if request.method == "GET":
        productsupplier = ProductSupplier.objects.all()
        serializer = ProductSupplierSerializer(productsupplier, many = True)
        return Response(serializer.data, status=status.HTTP_200_OK)
    elif request.method == "POST":
        serializer = ProductSupplierSerializer(data = request.data)
        if serializer.is_valid():
            serializer.save(
                created_by = request.user.employee
            )
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        else:
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

@api_view(["GET","PUT","DELETE"])
@permission_classes([IsAuthenticated])
def productsupplier_update(request, product_code, supplier_id):
    try:
        productsupplier = ProductSupplier.objects.get(product__uuid_code=product_code, supplier__uuid=supplier_id)
    except ProductSupplier.DoesNotExist:
        return Response(
            {"message":f"productsupplier doesnot exist for {product_code}&{supplier_id}"},
            status=status.HTTP_404_NOT_FOUND
        )
    if request.method == "GET":
        serializer = ProductSupplierSerializer(productsupplier)
        return Response(serializer.data, status=status.HTTP_200_OK)
    elif request.method == "PUT":
        serializer = ProductSupplierSerializer(productsupplier, data = request.data, partial = True)
        if serializer.is_valid():
            serializer.save(
                updated_by = request.user.employee
            )
            return Response(serializer.data, status=status.HTTP_200_OK)
        else:
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    elif request.method == "DELETE":
        productsupplier.is_active = False
        productsupplier.updated_by = request.user.employee
        productsupplier.save(
            update_fields=["is_active","updated_by"]
        )
        return Response(
            {"message":"productsupplier deactivated successfully"},
            status=status.HTTP_200_OK
        )