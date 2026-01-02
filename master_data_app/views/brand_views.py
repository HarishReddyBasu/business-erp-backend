from django.shortcuts import render
from rest_framework.decorators import api_view,permission_classes
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework import status

from master_data_app.models import Brand
from master_data_app.serializers.brand_serializers import BrandSerializer

@api_view(["GET","POST"])
@permission_classes([IsAuthenticated])
def list_for_brands(request):
    if request.method == "GET":
        brands = Brand.objects.all()
        serializer = BrandSerializer(brands, many = True)
        return Response(serializer.data, status=status.HTTP_200_OK)
    elif request.method == "POST":
        serializer = BrandSerializer(data = request.data)

        if serializer.is_valid():
            serializer.save(
                created_by = request.user.employee,
                updated_by = request.user.employee
            )
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        else:
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
        
@api_view(["GET","PUT","DELETE"])
@permission_classes([IsAuthenticated])
def brand_update(request,brand_code):
        try:
            brand = Brand.objects.get(uuid_code=brand_code)
            if request.method == "GET":
                 serializer = BrandSerializer(brand)
                 return Response(serializer.data, status=status.HTTP_200_OK)
            elif request.method == "PUT":
                 serializer = BrandSerializer(brand, data=request.data, partial=True)
                 if serializer.is_valid():
                      serializer.save(
                           updated_by = request.user.employee
                      )
                      return Response(serializer.data, status=status.HTTP_202_ACCEPTED)
                 else:
                      return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
            elif request.method == "DELETE":
                 brand.is_active = False
                 brand.updated_by = request.user.employee
                 brand.save(
                    update_fields=["is_active","updated_by"]
                        )
                 return Response(
                      {"message":"Brand Deactivated successfully"},
                      status=status.HTTP_200_OK
                 )
        except Brand.DoesNotExist:
            return Response(
                {"message":"Brand not found"},
                status=status.HTTP_404_NOT_FOUND
            )