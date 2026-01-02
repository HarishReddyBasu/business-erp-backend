from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework import status
from django.shortcuts import get_object_or_404

from outlet_app.models import OutletStock
from outlet_app.serializers.outlet_stock_serializers import OutletStockSerializer

@api_view(["GET"])
@permission_classes([IsAuthenticated])
def outlet_stock_list(request):
    """
    List stock for all outlets (read-only).
    """
    stocks = OutletStock.objects.select_related("outlet", "product")
    serializer = OutletStockSerializer(stocks, many=True)
    return Response(serializer.data, status=status.HTTP_200_OK)

@api_view(["GET"])
@permission_classes([IsAuthenticated])
def outlet_stock_by_outlet(request, outlet_uuid):
    """
    Get stock for a specific outlet.
    """
    stocks = OutletStock.objects.filter(outlet__uuid_code=outlet_uuid)

    if not stocks.exists():
        return Response(
            {"message": "No stock found for this outlet"},
            status=status.HTTP_404_NOT_FOUND
        )

    serializer = OutletStockSerializer(stocks, many=True)
    return Response(serializer.data, status=status.HTTP_200_OK)

@api_view(["GET"])
@permission_classes([IsAuthenticated])
def outlet_stock_detail(request, outlet_uuid, product_uuid):
    """
    Get stock of a specific product in an outlet.
    """
    stock = get_object_or_404(
        OutletStock,
        outlet__uuid_code=outlet_uuid,
        product__uuid_code=product_uuid
    )

    serializer = OutletStockSerializer(stock)
    return Response(serializer.data, status=status.HTTP_200_OK)

@api_view(["GET"])
@permission_classes([IsAuthenticated])
def outlet_stock_by_product(request, outlet_uuid, product_uuid):
    """
    Get stock of a specific product in an outlet.
    """
    stock = get_object_or_404(
        OutletStock,
        product__uuid_code=product_uuid
    )

    serializer = OutletStockSerializer(stock)
    return Response(serializer.data, status=status.HTTP_200_OK)