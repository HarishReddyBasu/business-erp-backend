from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework import status
from django.shortcuts import get_object_or_404

from outlet_app.models import SaleReturn, SaleItem
from outlet_app.serializers.sale_return_serializers import SaleReturnSerializer
from inventory_app.services.stock_movement_service import create_sale_return_stock_movement

@api_view(["GET"])
@permission_classes([IsAuthenticated])
def sale_return_list(request):
    """
    List all sale returns.
    """
    returns = SaleReturn.objects.select_related(
        "sale", "product", "created_by"
    ).order_by("-created_at")

    serializer = SaleReturnSerializer(returns, many=True)
    return Response(serializer.data, status=status.HTTP_200_OK)

@api_view(["GET"])
@permission_classes([IsAuthenticated])
def sale_return_by_sale(request, sale_uuid):
    """
    List all returns for a specific sale.
    """
    returns = SaleReturn.objects.filter(
        sale__uuid_code=sale_uuid
    ).select_related("product")

    if not returns.exists():
        return Response(
            {"message": "No returns found for this sale"},
            status=status.HTTP_404_NOT_FOUND
        )

    serializer = SaleReturnSerializer(returns, many=True)
    return Response(serializer.data, status=status.HTTP_200_OK)

@api_view(["POST"])
@permission_classes([IsAuthenticated])
def sale_return_create(request):
    """
    Create a sale return.
    """
    serializer = SaleReturnSerializer(data=request.data)

    if not serializer.is_valid():
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    sale_return = serializer.save(
        created_by=request.user.employee
    )

    # STOCK IN
    create_sale_return_stock_movement(sale_return)
    
    return Response(
        SaleReturnSerializer(sale_return).data,
        status=status.HTTP_201_CREATED
    )
