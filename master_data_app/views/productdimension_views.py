from rest_framework.decorators import api_view,permission_classes
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework import status

from master_data_app.models import ProductDimension
from master_data_app.serializers.productdimension_serializers import ProductDimensionSerializer

@api_view(["GET","POST"])
@permission_classes([IsAuthenticated])
def productdimension_list(request):
    if request.method == "GET":
        productdimension = ProductDimension.objects.all()
        serializer = ProductDimensionSerializer(productdimension, many = True)
        return Response(serializer.data, status=status.HTTP_200_OK)
    elif request.method == "POST":
        serializer = ProductDimensionSerializer(data = request.data)
        if serializer.is_valid():
            serializer.save(
                created_by = request.user.employee
            )
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        else:
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    
@api_view(["GET","PUT","DELETE"])
@permission_classes([IsAuthenticated])
def productdimension_update(request, product_code, measure_code):
    try:
        productdimension = ProductDimension.objects.get(product__uuid_code=product_code,
                                                    measurement__uuid_code=measure_code)
    except ProductDimension.DoesNotExist:
        return Response(
            {"message":f"productdimension for this {product_code} & {measure_code} does not exist"},
            status=status.HTTP_404_NOT_FOUND
        )
    if request.method == "GET":
        serializer = ProductDimensionSerializer(productdimension)
        return Response(serializer.data, status=status.HTTP_200_OK)
    elif request.method == "PUT":
        serializer = ProductDimensionSerializer(productdimension, data=request.data, partial=True)
        if serializer.is_valid():
            serializer.save(
                updated_by = request.user.employee
            )
            return Response(serializer.data, status=status.HTTP_200_OK)
        else:
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    elif request.method == "DELETE":
        productdimension.is_active = False
        productdimension.updated_by = request.user.employee
        productdimension.save(
            update_fields=["is_active","updated_by"]
        )
        return Response(
            {"message":f"productdimension for product {product_code} & {measure_code} is deactiated"},
            status=status.HTTP_200_OK
        )