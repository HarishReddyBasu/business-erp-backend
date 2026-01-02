from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework import status
from django.shortcuts import get_object_or_404

from inventory_app.models import StockTransferRequest
from inventory_app.serializers.stock_transfer_request_serializers import StockTransferRequestSerializer

@api_view(["GET"])
@permission_classes([IsAuthenticated])
def stock_transfer_request_list(request):
    """
    List all stock transfer requests.
    """
    requests = StockTransferRequest.objects.all().order_by("-created_at")
    serializer = StockTransferRequestSerializer(requests, many=True)
    return Response(serializer.data, status=status.HTTP_200_OK)


@api_view(["GET"])
@permission_classes([IsAuthenticated])
def stock_transfer_request_detail(request, uuid_code):
    """
    Get a single stock transfer request by UUID.
    """
    transfer_request = get_object_or_404(
        StockTransferRequest,
        uuid_code=uuid_code
    )

    serializer = StockTransferRequestSerializer(transfer_request)
    return Response(serializer.data, status=status.HTTP_200_OK)

@api_view(["POST"])
@permission_classes([IsAuthenticated])
def stock_transfer_request_create(request):
    """
    Create a new stock transfer request.
    """
    serializer = StockTransferRequestSerializer(data=request.data)

    if serializer.is_valid():
        serializer.save(
            requested_by=request.user.employee
            )
    else:
        return Response(serializer.errors,status=status.HTTP_400_BAD_REQUEST)
    
    return Response(serializer.data,status=status.HTTP_201_CREATED)

    
