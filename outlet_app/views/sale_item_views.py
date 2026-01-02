from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework import status
from django.shortcuts import get_object_or_404

from outlet_app.models import SaleItem, Sale
from outlet_app.serializers.sale_item_serializers import SaleItemSerializer
from inventory_app.services.stock_movement_service import (
    create_sale_stock_movement
)

@api_view(["GET"])
@permission_classes([IsAuthenticated])
def sale_item_list(request, sale_uuid):
    """
    List all items for a given sale.
    """
    sale = get_object_or_404(Sale, uuid_code=sale_uuid)

    items = SaleItem.objects.filter(sale=sale).select_related("product")

    serializer = SaleItemSerializer(items, many=True)
    return Response(serializer.data, status=status.HTTP_200_OK)

@api_view(["GET"])
@permission_classes([IsAuthenticated])
def sale_item_detail(request, item_uuid):
    """
    Retrieve a specific sale item.
    """
    item = get_object_or_404(SaleItem, uuid_code=item_uuid)
    serializer = SaleItemSerializer(item)
    return Response(serializer.data, status=status.HTTP_200_OK)

@api_view(["POST"])
@permission_classes([IsAuthenticated])
def sale_item_create(request):
    """
    Create a sale item.
    """
    serializer = SaleItemSerializer(data=request.data)

    if not serializer.is_valid():
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    
    sale_item = serializer.save(
    created_by=request.user.employee
    )
    
    # STOCK OUT happens here
    create_sale_stock_movement(sale_item)

    return Response(
        SaleItemSerializer(sale_item).data,
        status=status.HTTP_201_CREATED
    )
