from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework import status
from django.shortcuts import get_object_or_404

from inventory_app.models import StockMovement
from inventory_app.serializers.stock_movement_serializers import StockMovementSerializer
from master_data_app.models import ProductMaster,Warehouse,Outlet

@api_view(["GET"])
@permission_classes([IsAuthenticated])
def stock_movement_list(request):
    """
    List all stock movements (ledger view).
    """
    movements = StockMovement.objects.all().order_by("-created_at")
    serializer = StockMovementSerializer(movements, many=True)
    return Response(serializer.data, status=status.HTTP_200_OK)

@api_view(["GET"])
@permission_classes([IsAuthenticated])
def stock_movement_by_product(request, product_uuid):
    """
    List stock movements for a specific product.
    """
    get_object_or_404(ProductMaster, uuid_code=product_uuid)
    movements = StockMovement.objects.filter(
        product__uuid_code=product_uuid
    ).order_by("-created_at")

    serializer = StockMovementSerializer(movements, many=True)
    return Response(serializer.data, status=status.HTTP_200_OK)

@api_view(["GET"])
@permission_classes([IsAuthenticated])
def stock_movement_by_warehouse(request, warehouse_uuid):
    """
    List stock movements for a specific warehouse.
    """
    get_object_or_404(Warehouse, uuid_code=warehouse_uuid)
    movements = StockMovement.objects.filter(
        warehouse__uuid_code=warehouse_uuid
    ).order_by("-created_at")

    serializer = StockMovementSerializer(movements, many=True)
    return Response(serializer.data, status=status.HTTP_200_OK)

@api_view(["GET"])
@permission_classes([IsAuthenticated])
def stock_movement_by_outlet(request, outlet_uuid):
    """
    List stock movements for a specific outlet.
    """
    get_object_or_404(Outlet, uuid_code=outlet_uuid)
    movements = StockMovement.objects.filter(
        outlet__uuid_code=outlet_uuid
    ).order_by("-created_at")

    serializer = StockMovementSerializer(movements, many=True)
    return Response(serializer.data, status=status.HTTP_200_OK)
