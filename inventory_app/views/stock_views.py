from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework import status
from django.shortcuts import get_object_or_404

from inventory_app.models import Stock
from inventory_app.serializers.stock_serializers import StockSerializer
from master_data_app.models import ProductMaster,Warehouse,Outlet

@api_view(["GET"])
@permission_classes([IsAuthenticated])
def stock_list(request):
    """
    List all stock balances (snapshot view).
    """
    stocks = Stock.objects.all().order_by("product")
    serializer = StockSerializer(stocks, many=True)
    return Response(serializer.data, status=status.HTTP_200_OK)

@api_view(["GET"])
@permission_classes([IsAuthenticated])
def stock_by_product(request, product_uuid):
    """
    Get stock for a specific product across all locations.
    """
    get_object_or_404(ProductMaster, uuid_code=product_uuid)
    stocks = Stock.objects.filter(product__uuid_code=product_uuid)
    serializer = StockSerializer(stocks, many=True)
    return Response(serializer.data, status=status.HTTP_200_OK)

@api_view(["GET"])
@permission_classes([IsAuthenticated])
def stock_by_warehouse(request, warehouse_uuid):
    """
    Get stock for all products in a warehouse.
    """
    get_object_or_404(Warehouse, uuid_code=warehouse_uuid)
    stocks = Stock.objects.filter(warehouse__uuid_code=warehouse_uuid)
    serializer = StockSerializer(stocks, many=True)
    return Response(serializer.data, status=status.HTTP_200_OK)

@api_view(["GET"])
@permission_classes([IsAuthenticated])
def stock_by_outlet(request, outlet_uuid):
    """
    Get stock for all products in an outlet.
    """
    get_object_or_404(Outlet, uuid_code=outlet_uuid)
    stocks = Stock.objects.filter(outlet__uuid_code=outlet_uuid)
    serializer = StockSerializer(stocks, many=True)
    return Response(serializer.data, status=status.HTTP_200_OK)

