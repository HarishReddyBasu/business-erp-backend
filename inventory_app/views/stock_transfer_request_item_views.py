from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework import status

from django.shortcuts import get_object_or_404

from inventory_app.models import StockTransferRequest,StockTransferRequestItem
from inventory_app.serializers.stock_transfer_request_item_serializers import StockTransferRequestItemSerializer

@api_view(["GET"])
@permission_classes([IsAuthenticated])
def stock_transfer_request_item_list(request, request_uuid):
    """
    List all items for a given stock transfer request.
    """
    transfer_request = get_object_or_404(
        StockTransferRequest,
        uuid_code=request_uuid
    )

    items = StockTransferRequestItem.objects.filter(
        transfer_request=transfer_request
    )

    serializer = StockTransferRequestItemSerializer(items, many=True)
    return Response(serializer.data, status=status.HTTP_200_OK)

@api_view(["POST"])
@permission_classes([IsAuthenticated])
def stock_transfer_request_item_create(request, request_uuid):
    """
    Add an item to a stock transfer request.
    """
    transfer_request = get_object_or_404(
        StockTransferRequest,
        uuid_code=request_uuid
    )

    serializer = StockTransferRequestItemSerializer(data=request.data)

    if not serializer.is_valid():
        return Response(
            serializer.errors,
            status=status.HTTP_400_BAD_REQUEST
        )

    serializer.save(
        transfer_request=transfer_request,
        created_by=request.user.employee
    )

    return Response(
        serializer.data,
        status=status.HTTP_201_CREATED
    )
