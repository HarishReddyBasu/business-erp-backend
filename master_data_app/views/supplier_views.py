from rest_framework.decorators import api_view,permission_classes
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework import status

from master_data_app.models import Supplier
from master_data_app.serializers.supplier_serializers import SupplierSerializer

@api_view(["GET","POST"])
@permission_classes([IsAuthenticated])
def supplier_list(request):
    if request.method == "GET":
        supplier = Supplier.objects.all()
        serializer = SupplierSerializer(supplier, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)
    elif request.method == "POST":
        serializer = SupplierSerializer(data = request.data)

        if serializer.is_valid():
            serializer.save(
                created_by = request.user.employee
            )
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        else:
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
        
@api_view(["GET","PUT","DELETE"])
@permission_classes([IsAuthenticated])
def supplier_update(request, supplier_id):
    try:
        supplier = Supplier.objects.get(uuid_code=supplier_id)
    except Supplier.DoesNotExist:
        return Response(
            {"Message":f"Supplier {supplier_id} does not exist"},
            status=status.HTTP_404_NOT_FOUND
        )
    if request.method == "GET":
        serializer = SupplierSerializer(supplier)
        return Response(serializer.data, status=status.HTTP_200_OK)
    elif request.method == "PUT":
        serializer = SupplierSerializer(supplier, data = request.data, partial = True)
        if serializer.is_valid():
            serializer.save(
                updated_by = request.user.employee
            )
            return Response(serializer.data, status=status.HTTP_200_OK)
        else:
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    elif request.method == "DELETE":
        supplier.is_active = False
        supplier.updated_by = request.user.employee
        supplier.save(
            update_fields = ["is_active","updated_by"]
        )
        return Response(
            {"message":f"supplier {supplier_id} deactivated successfully"},
            status=status.HTTP_200_OK
        )